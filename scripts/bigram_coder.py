"""§2 demo: a word-bigram model of War and Peace plus an exact arithmetic coder (add-one smoothing, as in the notes)."""
import re
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import ceil, log2
from pathlib import Path

TEXT = Path(__file__).resolve().parents[1] / "data" / "war_and_peace_ru.txt"
START, END, UNK = "<s>", "</s>", "<unk>"
SKY = "Как же я не видал прежде этого высокого неба?"
LAMBDA = 0.7


def volumes():
    parts = re.split(r"<<<< (.+?) >>>>\n", TEXT.read_text(encoding="utf-8"))
    return dict(zip(parts[1::2], parts[2::2]))


def sentences(text):
    for s in re.split(r"[.!?…]+", text):
        if w := re.findall(r"[а-яё]+", s.lower()):
            yield w


def tokenize(words):
    return [START] + words + [END]


def train(sents):
    context, pairs, unigram = Counter(), Counter(), Counter()
    for s in sents:
        w = tokenize(s)
        context.update(w[:-1])
        pairs.update(zip(w[:-1], w[1:]))
        unigram.update(w[1:])
    vocab = sorted(set(unigram) | {UNK})
    index = {v: i for i, v in enumerate(vocab)}
    successors = {}
    for (a, b), c in pairs.items():
        successors.setdefault(a, []).append((index[b], c))
    for a, lst in successors.items():
        lst.sort()
        successors[a] = ([i for i, _ in lst], [0] + list(accumulate(c for _, c in lst)))
    letters = Counter(ch for s in sents for w in s for ch in w + " ")
    return dict(context=context, pairs=pairs, unigram=unigram, vocab=vocab, index=index,
                successors=successors, letters=letters, tokens=sum(unigram.values()))


def prob(nxt, prev, m):
    return Fraction(m["pairs"][prev, nxt] + 1, m["context"][prev] + len(m["vocab"]))


def prob_interpolated(nxt, prev, m):
    uni = (m["unigram"][nxt] + 1) / (m["tokens"] + len(m["vocab"]))
    ml = m["pairs"][prev, nxt] / m["context"][prev] if m["context"][prev] else 0.0
    return LAMBDA * ml + (1 - LAMBDA) * uni


def spelling_bits(word, m):
    total = sum(m["letters"].values()) + len(m["letters"])
    return sum(-log2((m["letters"][ch] + 1) / total) for ch in word + " ")


def code_length(words, m, p=prob):
    w = [x if x in m["index"] or x == START else UNK for x in tokenize(words)]
    bits = sum(-log2(p(b, a, m)) for a, b in zip(w, w[1:]))
    return bits + sum(spelling_bits(x, m) for x in words if x not in m["index"])


def cumulative(word, prev, m):
    i = m["index"][word]
    idx, cum = m["successors"].get(prev, ([], [0]))
    k = bisect_left(idx, i)
    lo = i + cum[k]
    hi = lo + m["pairs"][prev, word] + 1
    den = m["context"][prev] + len(m["vocab"])
    return Fraction(lo, den), Fraction(hi, den)


def encode(words, m):
    low, high = Fraction(0), Fraction(1)
    w = tokenize(words)
    for a, b in zip(w, w[1:]):
        lo, hi = cumulative(b, a, m)
        low, high = low + (high - low) * lo, low + (high - low) * hi
    k = 0
    while True:
        n = ceil(low * 2**k)
        if Fraction(n, 2**k) < high:
            return format(n, f"0{k}b") if k else ""
        k += 1


def decode(bits, m):
    x = Fraction(int(bits, 2), 2 ** len(bits)) if bits else Fraction(0)
    prev, out = START, []
    while prev != END:
        for v in m["vocab"]:
            lo, hi = cumulative(v, prev, m)
            if lo <= x < hi:
                break
        x = (x - lo) / (hi - lo)
        out.append(v)
        prev = v
    return out[:-1]


def chars(sents):
    return sum(len(w) + 1 for s in sents for w in s)


def main():
    vols = volumes()
    all_sents = [s for v in vols.values() for s in sentences(v)]
    train_sents = [s for name in ("ТОМ 1", "ТОМ 2", "ТОМ 3") for s in sentences(vols[name])]
    test_sents = list(sentences(vols["ТОМ 4"]))

    m_train = train(train_sents)
    oov = sum(1 for s in test_sents for w in s if w not in m_train["index"])
    tokens = sum(len(s) for s in test_sents)
    print("part      sentences    words  letters+spaces  distinct words")
    for name, text in vols.items():
        s = list(sentences(text))
        print(f"{name:8s} {len(s):10,} {sum(map(len, s)):8,} {chars(s):15,} {len({w for x in s for w in x}):15,}")
    print(f"train: volumes 1-3, {len(train_sents):,} sentences, {sum(map(len, train_sents)):,} words, "
          f"{chars(train_sents):,} letters+spaces, vocabulary {len(m_train['vocab']):,} (incl. end and unknown markers)")
    once = sum(1 for c in m_train["pairs"].values() if c == 1)
    print(f"  {len(m_train['pairs']):,} distinct pairs (sentence start/end included), {once:,} seen once "
          f"({100 * once / len(m_train['pairs']):.0f} %)")
    print(f"test: volume 4, {len(test_sents):,} sentences, {tokens:,} words, unseen words {oov:,} ({100 * oov / tokens:.1f} %)")
    test_pairs = [p for s in test_sents for p in zip(tokenize(s)[:-1], tokenize(s)[1:])]
    new_pairs = sum(1 for p in test_pairs if p not in m_train["pairs"])
    print(f"  {len(test_pairs):,} pairs, never seen in training {new_pairs:,} ({100 * new_pairs / len(test_pairs):.0f} %)")
    for name, p in (("add-one", prob), (f"interpolated (lambda={LAMBDA})", prob_interpolated)):
        bits = sum(code_length(s, m_train, p) for s in test_sents)
        print(f"  {name:28s} {bits / chars(test_sents):.2f} bits per character (letters + spaces)")

    m_all = train(all_sents)
    in_sample = sum(code_length(s, m_all, prob_interpolated) for s in all_sents)
    print(f"whole novel, in-sample, interpolated: {in_sample / chars(all_sents):.2f} bits per character")

    sky = re.findall(r"[а-яё]+", SKY.lower())
    bits = encode(sky, m_all)
    assert decode(bits, m_all) == sky
    print(f"\nAusterlitz sentence ({len(sky)} words, {sum(len(w) + 1 for w in sky)} letters+spaces), model = whole novel, add-one:")
    print(f"  ideal {code_length(sky, m_all):.1f} bits, coded {len(bits)} bits: {bits}")
    w = tokenize(sky)
    for a, b in zip(w, w[1:]):
        print(f"  p({b} | {a}) = {m_all['pairs'][a, b] + 1}/{m_all['context'][a] + len(m_all['vocab'])} "
              f"-> {-log2(prob(b, a, m_all)):.2f} bits (pair seen {m_all['pairs'][a, b]}x)")
    print(f"  interpolated model: {code_length(sky, m_all, prob_interpolated):.1f} bits")


if __name__ == "__main__":
    main()
