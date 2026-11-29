"""Download War and Peace (Russian original, PSS vol. 9-12) from Russian Wikisource and save it as plain text.

Output: ../data/war_and_peace_ru.txt with '<<<< ТОМ n >>>>' / '<<<< ЭПИЛОГ >>>>' markers, footnotes removed.
The text is in the public domain; Wikisource page markup is CC BY-SA.
"""
import html
import re
import urllib.parse
import urllib.request
from pathlib import Path

PARTS = [("Том 1", "ТОМ 1"), ("Том 2", "ТОМ 2"), ("Том 3", "ТОМ 3"), ("Том 4", "ТОМ 4"), ("Эпилог", "ЭПИЛОГ")]
OUT = Path(__file__).resolve().parents[1] / "data" / "war_and_peace_ru.txt"


def fetch(subpage):
    query = urllib.parse.urlencode({"title": f"Война и мир (Толстой)/{subpage}", "action": "render"})
    req = urllib.request.Request("https://ru.wikisource.org/w/index.php?" + query,
                                 headers={"User-Agent": "CogSci-notes-study-script/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read().decode("utf-8")


def to_text(page):
    body = page[page.find('<div class="prp-pages-output"'):]
    body = re.sub(r"<(style|script)\b.*?</\1>", "", body, flags=re.S)
    body = re.sub(r'<span class="noprint ws-noexport pagenumber".*?</span>', "", body, flags=re.S)
    body = re.sub(r'<sup[^>]*class="reference".*?</sup>', "", body, flags=re.S)
    body = re.sub(r'<div class="references.*', "", body, flags=re.S)
    body = re.sub(r'<ol class="references.*', "", body, flags=re.S)
    body = re.sub(r"</(p|div|h\d)>|<br\s*/?>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body).replace("\u00a0", " ")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in body.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def main():
    chunks = []
    for subpage, marker in PARTS:
        text = to_text(fetch(subpage))
        print(f"{subpage}: {len(text):,} characters")
        chunks.append(f"<<<< {marker} >>>>\n{text}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(chunks) + "\n", encoding="utf-8")
    print(f"saved {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
