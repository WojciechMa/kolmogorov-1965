# How much information is in *War and Peace*?

**Kolmogorov's three approaches to the quantitative definition of information (1965), explained and implemented.**

In 1965 A. N. Kolmogorov asked: "What real meaning is there … in asking how much information is contained in *War and Peace*?" (p. 162). His short paper answers with three different definitions of information and founded what is now called **Kolmogorov complexity**. This site collects the material for a 15–20 minute talk on the paper: a summary, every equation explained step by step, and the three approaches tried out on Tolstoy's novel itself.

## The three approaches at a glance

| | §1 Combinatorial | §2 Probabilistic | §3 Algorithmic |
|---|---|---|---|
| **Information is …** | the logarithm of the number of possibilities, $\log_2 N$ | the average surprise under a probability distribution (Shannon) | the length of the shortest program that produces the object, $K$ |
| **It measures** | a set | a distribution | one individual object |
| ***War and Peace*, computed** | one of about $2^{5{,}075{,}000}$ grammatical Russian texts of its length | 2.47 bits per character with a word-pair model, on a volume it has not seen | at most 2.49 bits per character with the bz2 compressor; human guessers: 0.9–1.4 |
| **Weak spot** | measures the set, not the novel | there is no distribution over "possible novels" | cannot be computed; only upper bounds |

The same recipe runs through all three: *information = entropy − conditional entropy*, written $H(y)-H(y\mid x)$, $H_W(y)-H_W(y\mid x)$ and $K(y)-K(y\mid x)$.

## What is here

| Page | What it contains |
|---|---|
| [Summary](summary.md) | the paper in one page: argument, sections, assessment |
| [Every equation explained](equations.md) | all formulas of the paper with notation, symbol-by-symbol tables, worked examples and the path between them |
| [§1 Combinatorial in practice](implementation/combinatorial.md) | the novel as one row in a list of all grammatical texts; encodings, storage designs, the alphabet as a schema decision |
| [§2 Probabilistic in practice](implementation/probabilistic.md) | sentence counts and a word-pair model of the novel with an arithmetic coder |
| [§3 Algorithmic in practice](implementation/algorithmic.md) | compressors as upper bounds on $K$, information shared between the volumes, Kolmogorov's squares table |
| [Guess the next word](implementation/guessing-game.md) | play Kolmogorov's guessers on volume 4 against the word-pair model |
| [Talk outline](talk/outline.md) | slide-by-slide outline with speaker notes |
| [Slides](https://wojciechma.github.io/kolmogorov-1965/slides/) | the Marp slide deck |

## Reproducing the numbers

All numbers on the implementation pages come from the scripts in [`scripts/`](https://github.com/WojciechMa/kolmogorov-1965/tree/main/scripts):

| Script | What it does |
|---|---|
| `fetch_war_and_peace.py` | downloads the Russian original from Wikisource into `data/` (not part of the repository) |
| `war_and_peace_stats.py` | §1: size, alphabet, quotes, encodings of the Austerlitz sentence |
| `bigram_coder.py` | §2: word-pair model, test on an unseen volume (bits per character and next-word guessing), arithmetic coder |
| `algorithmic_demo.py` | §3: compressor bounds, information shared between volumes, squares table |
| `make_figures.py` | the figures used on the slides, including compressor bounds on the novel |
| `make_guessing_game.py` | the ten rounds of the guessing game, with the model's options and probabilities |
| `make_qr.py` | the QR code with the site address on the closing slide (uses Node.js: `npx qrcode`) |

The paper itself is not included: it is still under copyright. To rerun `inspect_pdfs.py`, place your own copy of the 1968 reprint in `data/kolmogorov65.pdf`.

## Sources

- A. N. Kolmogorov, "Three approaches to the quantitative definition of information", *Problemy Peredachi Informatsii* 1(1), 3–11, 1965. English translation: *International Journal of Computer Mathematics* 2 (1968), 157–168. Page numbers on this site refer to the 1968 reprint.
- L. N. Tolstoy, *Война и мир*, Russian original from the 90-volume *Complete Works*, vols. 9–12 (1928–1958), via Russian Wikisource. Public domain.

Notes, figures and slides: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT.
