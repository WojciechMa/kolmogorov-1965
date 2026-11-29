"""Figures for the Kolmogorov (1965) slides -> ../docs/figures/*.png

python make_figures.py        (the compression figure needs data/war_and_peace_ru.txt, see fetch_war_and_peace.py)
"""
import bz2
import lzma
import math
import os
import random
import zlib
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "docs", "figures")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 15, "axes.spines.top": False, "axes.spines.right": False})


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(path)


def entropy_budget():
    # Kolmogorov pp. 159-160: 1.9 +- 0.1 grammatical Russian; genre cuts to 1.1-1.2; verse needs ~0.4
    fig, ax = plt.subplots(figsize=(11, 4.2))
    rows = [
        ("Grammatical Russian\n(Ratner & Svetlova)", 1.9, 0.1, "#4c72b0"),
        ("After genre / style\nconstraints", 1.15, 0.05, "#55a868"),
        ("Needed for rhymed\niambic tetrameter", 0.4, 0, "#c44e52"),
    ]
    for i, (label, v, err, c) in enumerate(rows):
        ax.barh(i, v, xerr=err or None, color=c, capsize=6)
        txt = f"{v - err:.1f}–{v + err:.1f}" if i == 1 else (f"{v} ± {err}" if err else f"≈ {v}")
        ax.text(v + err + 0.04, i, txt, va="center")
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 2.3)
    ax.set_xlabel("bits per character (symbols incl. spaces)")
    ax.set_title("How much freedom is left for the poet?")
    save(fig, "entropy_budget.png")


def squares_mapping():
    # p. 163: each digit -> last digit of its square; 8 of 10 digits collide in pairs
    fig, ax = plt.subplots(figsize=(11, 4.2))
    order = [0, 1, 9, 2, 8, 3, 7, 4, 6, 5]  # digits grouped by shared output
    sx = {d: i for i, d in enumerate(order)}
    tx = {}
    for d in order:
        tx.setdefault(d * d % 10, []).append(sx[d])
    tx = {t: sum(xs) / len(xs) for t, xs in tx.items()}
    for d in order:
        t = d * d % 10
        pair = sum(1 for e in range(10) if e * e % 10 == t) > 1
        ax.annotate("", xy=(tx[t], 0.12), xytext=(sx[d], 0.88),
                    arrowprops=dict(arrowstyle="->", color="#c44e52" if pair else "#4c72b0", lw=2.5))
        ax.text(sx[d], 1.0, str(d), ha="center", fontsize=22)
    for t, x in tx.items():
        ax.text(x, -0.02, str(t), ha="center", va="top", fontsize=22)
    ax.text(-1.2, 1.0, "digit", ha="right", va="center")
    ax.text(-1.2, -0.15, "last digit\nof square", ha="right", va="center")
    ax.set_xlim(-3.5, 9.5)
    ax.set_ylim(-0.4, 1.15)
    ax.axis("off")
    ax.set_title("Red: two digits share an output → 1 bit lost (8 of 10 digits)")
    save(fig, "squares_mapping.png")


def compression():
    # A compressor gives an upper bound on K: K(x) <= len(compress(x)) + const.
    # Same text as algorithmic_demo.py, so the zlib / xz / bz2 numbers match the §3 page.
    from algorithmic_demo import volumes

    body = "".join(volumes().values())
    n = len(body)
    rng = random.Random(1965)
    symbols = sorted(set(body))
    h0 = -sum(c / n * math.log2(c / n) for c in Counter(body).values())
    shuffled = list(body)
    rng.shuffle(shuffled)
    samples = {
        "original": body,
        "shuffled": "".join(shuffled),
        "random": "".join(rng.choices(symbols, k=n)),
    }
    compressors = {
        "zlib": lambda b: zlib.compress(b, 9),
        "xz": lambda b: lzma.compress(b, preset=9 | lzma.PRESET_EXTREME),
        "bz2": lambda b: bz2.compress(b, 9),
    }
    print(f"War and Peace: {n:,} characters, {len(symbols)} distinct; "
          f"letter-frequency entropy {h0:.2f} bits/char; log2 {len(symbols)} = {math.log2(len(symbols)):.2f}")
    bpc = {}
    for sname, s in samples.items():
        raw = s.encode("utf-8")
        for cname, f in compressors.items():
            bpc[sname, cname] = 8 * len(f(raw)) / n
            print(f"  {sname:<9} {cname:<5} {bpc[sname, cname]:.2f} bits/char")

    def best(sname):
        return min(((bpc[sname, c], c) for c in compressors))

    (b_shuf, c_shuf), (b_rand, c_rand) = best("shuffled"), best("random")
    rows = [
        (f"Random symbols, uniform\nover the novel's {len(symbols)} ({c_rand})", b_rand),
        (f"Novel, characters\nshuffled ({c_shuf})", b_shuf),
        ("Novel, zlib", bpc["original", "zlib"]),
        ("Novel, xz", bpc["original", "xz"]),
        ("Novel, bz2", bpc["original", "bz2"]),
    ]
    fig, ax = plt.subplots(figsize=(11, 5.2))
    for i, (label, b) in enumerate(rows):
        ax.barh(i, b, color="#4c72b0")
        ax.text(b + 0.08, i, f"{b:.2f}", va="center")
    g = len(rows)
    ax.barh(g, 1.4 - 0.9, left=0.9, color="white", edgecolor="#4c72b0", hatch="//")
    ax.text(1.48, g, "0.9–1.4", va="center")
    ax.set_yticks(range(g + 1), [r[0] for r in rows] + ["Kolmogorov's human\nguessers (p. 167)"])
    ax.invert_yaxis()
    for x, label in ((math.log2(len(symbols)), f"log₂ {len(symbols)} = {math.log2(len(symbols)):.2f}"),
                     (h0, f"letter frequencies: {h0:.2f}")):
        ax.axvline(x, ls="--", color="grey")
        ax.text(x - 0.08, g + 0.45, label, color="grey", fontsize=12, ha="right", va="bottom")
    ax.set_xlim(0, 9)
    ax.set_xlabel("compressed size (bits per character)")
    ax.set_title(f"Upper bounds on K(War and Peace): {n:,} characters")
    save(fig, "compression.png")


if __name__ == "__main__":
    entropy_budget()
    squares_mapping()
    compression()
