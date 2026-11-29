"""Inspect the paper PDF (not included: place your copy at data/kolmogorov65.pdf) and dump page-marked text.

python inspect_pdfs.py                              -> report + data/kolmogorov65_pdftext.txt
python inspect_pdfs.py render kolmogorov65 0 1 2   -> data/kolmogorov65_p000.png ...
"""
import os
import sys
import fitz

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
PDFS = ["kolmogorov65"]
os.makedirs(DATA, exist_ok=True)

if len(sys.argv) > 1 and sys.argv[1] == "render":
    stem, pages = sys.argv[2], [int(a) for a in sys.argv[3:]]
    doc = fitz.open(os.path.join(DATA, stem + ".pdf"))
    for i in pages:
        path = os.path.join(DATA, f"{stem}_p{i:03d}.png")
        doc[i].get_pixmap(matrix=fitz.Matrix(2.5, 2.5)).save(path)
        print(path)
    sys.exit()

for stem in PDFS:
    doc = fitz.open(os.path.join(DATA, stem + ".pdf"))
    print(f"\n===== {stem}.pdf: {doc.page_count} pages =====")
    print({k: v for k, v in doc.metadata.items() if v})
    chunks = []
    for i, page in enumerate(doc):
        text = page.get_text()
        fonts = sorted({f[3] for f in page.get_fonts()})[:4]
        print(f"p{i:<3} {page.rect.width:.0f}x{page.rect.height:.0f}  chars={len(text):<6} imgs={len(page.get_images())}  fonts={fonts}")
        chunks.append(f"\n<<<< PDF PAGE {i} >>>>\n{text}")
    path = os.path.join(DATA, f"{stem}_pdftext.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(chunks))
    print(f"pdf text layer: {sum(len(c) for c in chunks):,} chars -> {path}")
