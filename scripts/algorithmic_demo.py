"""§3 demos on War and Peace: compressors as upper bounds on K, information shared between volumes, Kolmogorov's squares table."""
import bz2
import lzma
import random
import re
import zlib
from functools import lru_cache
from math import log2
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


@lru_cache(maxsize=None)
def C(s):
    return len(lzma.compress(s.encode("utf-8"), preset=9 | lzma.PRESET_EXTREME))


def volumes():
    parts = re.split(r"<<<< (.+?) >>>>\n", (DATA / "war_and_peace_ru.txt").read_text(encoding="utf-8"))
    return dict(zip(parts[1::2], parts[2::2]))


def upper_bounds(vols):
    body = "".join(vols.values())
    n, raw = len(body), body.encode("utf-8")
    print(f"== Upper bounds on K(War and Peace): {n:,} characters, UTF-8 {len(raw):,} bytes ==")
    for name, size in (("zlib -9", len(zlib.compress(raw, 9))), ("bz2 -9", len(bz2.compress(raw, 9))),
                       ("xz/lzma -9e", C(body))):
        print(f"  {name:12s} {size:>10,} bytes = {8 * size / n:.2f} bits per character")
    print(f"  Kolmogorov's guessers, 0.9-1.4 bits per character: {0.9 * n / 8:,.0f}-{1.4 * n / 8:,.0f} bytes")
    separate = sum(C(v) for v in vols.values())
    print(f"  volumes compressed separately {separate:,} bytes, together {C(body):,} bytes: "
          f"{separate - C(body):,} bytes of information the volumes share")


def squares():
    rng = random.Random(1965)
    n = 10_000
    x = "".join(rng.choice("0123456789") for _ in range(n))
    y = "".join(str(int(d) ** 2 % 10) for d in x)
    theory = (log2(10) - 0.8) * n
    estimate = 8 * (C(x) + C(y) - C(x + y))
    given = 8 * (C("".join(a + b for a, b in zip(x, y))) - C(x))
    print(f"\n== Kolmogorov's squares table (p. 163), n = {n:,} random digits ==")
    print(f"  information of y about x, theory (log2 10 - 0.8) n: {theory:,.0f} bits")
    print(f"  lzma estimate C(x) + C(y) - C(xy):               {estimate:,} bits ({100 * estimate / theory:.0f} %)")
    print(f"  lzma cost of y given x (tables interleaved):      {given:,} bits; true K(y|x) is a one-line program")


def main():
    vols = volumes()
    upper_bounds(vols)
    squares()


if __name__ == "__main__":
    main()
