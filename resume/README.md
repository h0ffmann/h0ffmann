# Two-page CVs

Edit [English](en.html) and [Japanese](ja.html) in reading order. Each section takes one
page. The shared [print rules](print.css) use points for the position of each block.
Keep each job and its list together in the source. A line break belongs inside the
same list item when a point spans two lines.

## Build

The build uses Python 3.11 on Linux, Poppler and the system fonts. The reference build
uses Ubuntu packages fonts-lmodern 2.005, fonts-noto-cjk 20240730 and fonts-font-awesome
4.7. The browser version comes from the pinned Playwright release.

From the root of the repository, with those packages installed, run these commands.

```sh
python3 -m venv build/resume-env
build/resume-env/bin/pip install -r resume/requirements.txt
build/resume-env/bin/python -m playwright install chromium --only-shell
build/resume-env/bin/python resume/build.py
build/resume-env/bin/python resume/build.py --check
```

The build reads no input PDF. It draws the contact icons from the local font and
uses the same date for each build. A different font or browser can change the bytes.
The last command rebuilds in memory and compares both files byte for byte.

## Check

The build checks the PDF tags, links, margins and page count. It compares the text of
each page with the source in order, ignoring white space. It uses MuPDF and Poppler
for this check. It also checks the sequence of jobs, projects and skills when Poppler
uses page geometry. A reader can group right-aligned dates separately.

Inspect both pages after a change. A text check cannot tell if a line covers another.
