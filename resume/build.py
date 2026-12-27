"""Build the two standalone CVs from semantic HTML. No input PDF required."""

import argparse
import pymupdf
import re
from pathlib import Path

from verify import verify

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
PDF = ROOT.parent / "pdf"


def icons():
    # Outline decorative glyphs so they cannot turn into words in extracted text.
    font = TTFont("/usr/share/fonts/truetype/font-awesome/fontawesome-webfont.ttf")
    glyphs = font.getGlyphSet()
    result = {}
    for name, code in zip(
        ("phone", "email", "globe", "linkedin", "github"),
        (0xF10B, 0xF0E0, 0xF0AC, 0xF08C, 0xF09B),
    ):
        key = font.getBestCmap()[code]
        pen = SVGPathPen(glyphs)
        glyphs[key].draw(pen)
        width = font["hmtx"][key][0]
        result[name] = (
            f'<svg viewBox="0 0 {width} 1792"><path fill="#737373" '
            f'transform="translate(0 1536) scale(1 -1)" d="{pen.getCommands()}"/></svg>'
        )
    result["orcid"] = (
        '<svg viewBox="0 0 20 20"><circle cx="10" cy="10" r="10" fill="#737373"/>'
        '<path stroke="white" fill="none" stroke-width="1.6" d="M5 5v1m0 2v7M9 6h2a4.5 4.5 0 0 1 0 9H9z"/></svg>'
    )
    return result


def mark_icons(data):
    # The pinned Chromium renderer emits one clipped graphics block per SVG.
    # Keep those outlines out of the reading tree even in untagged readers.
    doc = pymupdf.open(stream=data, filetype="pdf")
    page = doc[0]
    (ref,) = page.get_contents()
    delimiter = b"\nQ\nQ\n"
    blocks = page.read_contents().split(delimiter)
    count = 0
    for i, block in enumerate(blocks):
        if block.startswith(b"q\n") and b"BT\n" not in block and b"MCID" not in block:
            blocks[i] = b"/Artifact BMC\n" + block + b"\nEMC"
            count += 1
    if count != 6:
        raise ValueError("Unexpected contact icon structure")
    doc.update_stream(ref, delimiter.join(blocks))
    return doc.tobytes(no_new_id=True)


def render(browser, language):
    page = browser.new_page(locale=language, timezone_id="UTC")
    page.goto((ROOT / f"{language}.html").as_uri())
    page.emulate_media(media="print")
    page.evaluate(
        """async icons => {
        for (const [name, svg] of Object.entries(icons)) {
            const el = document.querySelector('.icon.' + name);
            if (el) el.innerHTML = svg;
        }
        await document.fonts.ready;
        for (const line of document.querySelectorAll('.line')) {
            const [left, right] = line.children;
            if (right) {
                const a = left.getBoundingClientRect(), b = right.getBoundingClientRect();
                if (a.right > b.left) throw Error(line.innerText);
                continue;
            }
            const ratio = line.clientWidth / left.getBoundingClientRect().width;
            if (ratio < .89) throw Error('Line too long: ' + line.innerText);
            if (ratio < 1) {
                const size = parseFloat(getComputedStyle(left).fontSize);
                let fit = size * ratio;
                do {
                    left.style.fontSize = fit + "px";
                    fit -= 0.1;
                } while (left.getBoundingClientRect().width > line.clientWidth && fit > size * .88);
            }
        }
    }""",
        icons(),
    )
    source = page.evaluate("""() => ({
        pages: [...document.querySelectorAll('section')].map(el => el.textContent),
        links: [...document.links].map(a => a.href).filter(url => !url.startsWith('file:')),
        tags: Object.fromEntries(['h1','h2','h3','ul','li','p'].map(tag =>
            [tag === 'ul' ? 'L' : tag.toUpperCase(), document.querySelectorAll(tag).length]))
    })""")
    data = page.pdf(
        tagged=True, outline=True, prefer_css_page_size=True, print_background=True
    )
    page.close()
    if language == "en":
        data = mark_icons(data)
    # Preserve xref offsets when removing the two wall-clock timestamps.
    data = re.sub(rb"D:\d{14}", b"D:20261227000000", data)
    verify(data, source, language)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for lang, suffix in [("en", ""), ("ja", ".ja")]:
            file = PDF / f"Matheus_Hoffmann_CV_2026-11{suffix}.pdf"
            data = render(browser, lang)
            if args.check:
                if data != file.read_bytes():
                    raise SystemExit(f"Stale output: {file}")
            else:
                file.write_bytes(data)
        browser.close()


if __name__ == "__main__":
    main()
