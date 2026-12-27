"""Check PDF structure, content order, and link targets before publishing."""

import re
import subprocess
from collections import Counter
from urllib.parse import unquote

import pymupdf


def compact(text):
    return "".join(text.split())


def verify(data, source, language):
    def poppler(*args):
        return subprocess.check_output(args, input=data).decode()

    doc = pymupdf.open(stream=data, filetype="pdf")
    if len(doc) != 2:
        raise ValueError(f"{language}: expected two pages")
    structure = poppler("pdfinfo", "-struct", "-")
    for tag, count in source["tags"].items():
        if len(re.findall(rf"^\s*{tag} \(", structure, re.M)) != count:
            raise ValueError(f"{language}: PDF tag count differs for {tag}")
    urls = Counter(
        unquote(link["uri"]).rstrip("/")
        for page in doc
        for link in page.get_links()
        if link.get("uri")
    )
    if urls != Counter(unquote(url).rstrip("/") for url in source["links"]):
        raise ValueError(f"{language}: PDF link destinations changed")
    for page, text in zip(doc, source["pages"]):
        number = str(page.number + 1)
        expected = compact(text)
        native = page.get_text()
        raw = poppler("pdftotext", "-raw", "-f", number, "-l", number, "-", "-")
        for tool, result in [("MuPDF", native), ("Poppler", raw)]:
            if compact(result) != expected:
                raise ValueError(
                    f"{language} p{number}: {tool} text differs from source order"
                )
        for word in page.get_text("words"):
            if word[0] < 42 or word[2] > 558 or word[1] < 25 or word[3] > 812:
                raise ValueError(f"{language} p{number}: outside margins: {word[4]}")
    # Geometric extractors may group dates and contact fields by column.
    # Require the actual experience and project sequences in both modes.
    common = [
        "LabECO",
        "ReNOMO",
        "WAVEWATCH III",
        "18.68",
        "2027",
        "TXP/ITV",
        "Signifyd",
        "Elemeno AI",
        "Broad",
        "Guiabolso",
        "Stone",
        "LIOC",
    ]
    projects = [
        "marola.dev",
        "marola-ml",
        "Mistral 5 Nano Preview",
        "95B",
        "MXFP4",
        "Hugging Face",
        "NixOS",
        "Hostinger",
        "room",
        "Google AX",
    ]
    skills = (
        ["時系列予測", "ライフサイクル", "OpenRouter", "学歴", "Scuba Diving", "3h09"]
        if language == "ja"
        else [
            "Skills",
            "time-series forecasting",
            "ML model lifecycle",
            "OpenRouter",
            "Education",
            "Scuba Diving",
            "3h09",
        ]
    )
    order = common + (skills + projects if language == "ja" else projects + skills)
    for mode in [[], ["-layout"]]:
        text = poppler("pdftotext", *mode, "-", "-")
        if language == "en" and (
            "Experience" not in text or "Technical Projects and Open Source" not in text
        ):
            raise ValueError("Split heading in English PDF")
        rest = compact(text)
        for key in order:
            _, match, rest = rest.partition(compact(key))
            if not match:
                raise ValueError(f"{language}: missing or misplaced {key} in {mode}")
    print(
        f"{language}: 2 pages, {sum(urls.values())} links, structure and reading order verified"
    )
