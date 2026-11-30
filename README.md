# kolmogorov-1965

**How much information is in *War and Peace*?** Notes, equations and code for a talk on A. N. Kolmogorov, "Three approaches to the quantitative definition of information" (1965).

Website: **https://wojciechma.github.io/kolmogorov-1965/**

## Contents

| Path | What it is |
|---|---|
| `docs/` | the website: summary, every equation explained, the three approaches implemented on *War and Peace*, talk outline |
| `docs/slides/slides.md` | Marp slide deck; published as HTML at `/slides/` |
| `docs/figures/` | figures used on the slides |
| `scripts/` | Python scripts that produce every number on the implementation pages |
| `data/` | source texts; **not in the repository** (see below) |

## Build the website locally

```
pip install -r requirements-docs.txt
mkdocs serve
```

The site is built and published by GitHub Actions on every push to `main` (`.github/workflows/pages.yml`).

## Reproduce the numbers

```
pip install -r requirements.txt
python scripts/fetch_war_and_peace.py      # downloads the novel to data/war_and_peace_ru.txt
python scripts/war_and_peace_stats.py      # §1
python scripts/bigram_coder.py             # §2
python scripts/algorithmic_demo.py         # §3
python scripts/make_figures.py             # slide figures; the compression figure uses the novel
python scripts/make_qr.py                  # QR code for the closing slide; needs Node.js (npx)
```

`inspect_pdfs.py` needs the paper itself. It is still under copyright and therefore not included: place your own copy at `data/kolmogorov65.pdf` and run `python scripts/inspect_pdfs.py` to extract its text.

## Sources and licences

- Kolmogorov, A. N. (1965). *Problemy Peredachi Informatsii* 1(1), 3–11. English: *Int. J. Computer Mathematics* 2 (1968), 157–168.
- Tolstoy, L. N. *Война и мир*, 90-volume *Complete Works*, vols. 9–12, via Russian Wikisource (public domain; transcription CC BY-SA 4.0).

Code: [MIT](LICENSE). Notes, figures and slides: [CC BY 4.0](LICENSE-docs).
