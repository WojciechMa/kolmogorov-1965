"""§1 numbers for War and Peace: size, alphabet, quote locations, and storage of the Austerlitz sentence."""
import math
import re
from collections import Counter
from pathlib import Path

TEXT = Path(__file__).resolve().parents[1] / "data" / "war_and_peace_ru.txt"
H_GRAMMAR = 1.9
QUOTES = {
    "Austerlitz sky": "Как же я не видал прежде этого высокого неба?",
    "opening line": "— Eh bien, mon prince. Gênes et Lucques ne sont plus que des apanages, des поместья, de la famille Buonaparte.",
    "first Russian sentence": "Так говорила в июле 1805 года известная Анна Павловна Шерер, фрейлина и приближенная "
                              "императрицы Марии Феодоровны, встречая важного и чиновного князя Василия, первого "
                              "приехавшего на ее вечер.",
}
CYR = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
RU_ALPHABET = " " + "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


def volumes(text):
    parts = re.split(r"<<<< (.+?) >>>>\n", text)
    return dict(zip(parts[1::2], parts[2::2]))


def locate(text, quote):
    pos = text.find(quote)
    vol = part = chapter = None
    for line in text[:pos].splitlines():
        if m := re.fullmatch(r"<<<< (.+?) >>>>", line):
            vol, part, chapter = m.group(1), None, None
        elif line.startswith("ЧАСТЬ "):
            part, chapter = line.rstrip("."), None
        elif re.fullmatch(r"[IVXLC]+\.", line):
            chapter = line.rstrip(".")
    return vol, part, chapter


def words(s):
    return re.findall(r"[а-яё]+", s.lower())


def main():
    text = TEXT.read_text(encoding="utf-8")
    vols = volumes(text)
    body = "".join(vols.values())
    n = len(body)
    print(f"== The novel ==\ncharacters: {n:,}  UTF-8: {len(body.encode()):,} bytes")
    for name, v in vols.items():
        print(f"  {name:8s} {len(v):>9,} characters")

    kinds = Counter("cyrillic" if c.lower() in CYR else "latin" if c.isalpha() else "digit" if c.isdigit()
                    else "space" if c.isspace() else "other" for c in body)
    print("\n== Alphabet (schema) ==")
    for k, v in kinds.most_common():
        print(f"  {k:9s} {v:>9,}  {100 * v / n:5.2f} %")
    distinct = len(set(body))
    print(f"  distinct characters: {distinct}  -> fixed code {math.ceil(math.log2(distinct))} bits/char "
          f"(vs {math.ceil(math.log2(len(RU_ALPHABET)))} for 33 letters + space)")
    print(f"  pre-1918 letters present: {dict(Counter(c for c in body if c in 'іѣѳѵІѢѲѴ'))}")
    mir = Counter(w for w in words(body) if w in ("мир", "мира", "миру", "миром", "мире"))
    print(f"  'мир' forms (peace or world? modern spelling cannot tell): {sum(mir.values())} {dict(mir)}")

    print("\n== Quotes ==")
    for name, q in QUOTES.items():
        print(f"  {name}: {'found' if q in body else 'MISSING'} at {locate(text, q)}")

    sky = QUOTES["Austerlitz sky"]
    letters = "".join(c for c in sky.lower() if c in CYR or c == " ")
    vocab = set(words(body))
    id_bits = math.ceil(math.log2(len(vocab)))
    six = " ".join(format(RU_ALPHABET.index(c), "06b") for c in letters)
    print(f"\n== Storing the Austerlitz sentence ({len(sky)} characters, {len(letters)} letters+spaces) ==")
    print(f"  UTF-16 {8 * len(sky.encode('utf-16-le'))} bits: {sky.encode('utf-16-le')[:12].hex(' ').upper()} ...")
    print(f"  UTF-8  {8 * len(sky.encode())} bits: {sky.encode()[:12].hex(' ').upper()} ...")
    print(f"  cp1251 {8 * len(sky.encode('cp1251'))} bits: {sky.encode('cp1251').hex(' ').upper()}")
    print(f"  6-bit  {6 * len(letters)} bits (letters+spaces only): {six[:55]} ...")
    print(f"  word IDs: {len(words(sky))} words x {id_bits} bits = {len(words(sky)) * id_bits} bits "
          f"(vocabulary {len(vocab):,} word forms)")
    print(f"  §1 index: {H_GRAMMAR} x {len(letters)} = {H_GRAMMAR * len(letters):.0f} bits; "
          f"N ~ 2^{H_GRAMMAR * len(letters):.1f} = {2 ** (H_GRAMMAR * len(letters)):.2g} texts")

    nl = sum(1 for c in body.lower() if c in CYR or c == " ")
    print(f"\n== Whole novel under §1 ==\n  Cyrillic letters+spaces: {nl:,}; index ~ {H_GRAMMAR} x n = "
          f"{H_GRAMMAR * nl / 8 / 1e6:.2f} MB vs UTF-8 {len(body.encode()) / 1e6:.2f} MB")

    sky_forms = re.compile(r"\bнеб(о|а|у|ом|е|еса|ес)\b", re.I)
    counts = []
    vol = part = chapter = None
    buf = []
    for line in text.splitlines():
        head = re.fullmatch(r"<<<< (.+?) >>>>", line) or line.startswith("ЧАСТЬ ") or re.fullmatch(r"[IVXLC]+\.", line)
        if head:
            if buf:
                counts.append(((vol, part, chapter), len(sky_forms.findall("\n".join(buf))), sum(map(len, buf))))
            buf = []
            if m := re.fullmatch(r"<<<< (.+?) >>>>", line):
                vol, part, chapter = m.group(1), None, None
            elif line.startswith("ЧАСТЬ "):
                part, chapter = line.rstrip("."), None
            else:
                chapter = line.rstrip(".")
        else:
            buf.append(line)
    counts.append(((vol, part, chapter), len(sky_forms.findall("\n".join(buf))), sum(map(len, buf))))
    total = sum(c for _, c, _ in counts)
    print(f"\n== 'небо' (sky) is bursty: {total} occurrences in {len(counts)} chapters ==")
    for loc, c, size in sorted(counts, key=lambda x: -x[1])[:5]:
        print(f"  {loc}: {c} ({1000 * c / size:.2f} per 1,000 chars)")
    print(f"  novel average: {1000 * total / n:.3f} per 1,000 chars")


if __name__ == "__main__":
    main()
