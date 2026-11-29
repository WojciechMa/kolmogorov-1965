# Algorithmic approach in practice — the complexity of *War and Peace*

The §3 counterpart of [the combinatorial](combinatorial.md) and [the probabilistic](probabilistic.md) implementation examples. The same object, *War and Peace* and its Austerlitz sentence, is used once more, now with Kolmogorov's idea: the information in an object is the length of the shortest program that produces it. The formulas are [3.f], [3.k], [3.l], [3.m] and [4.a]–[4.b] in [the equation guide](../equations.md). Numbers marked *computed* come from [scripts/algorithmic_demo.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/algorithmic_demo.py), from [scripts/make_figures.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/make_figures.py) (the shuffled and random baselines in section 4) or, where stated, from the earlier files.

---

## 1 · Kolmogorov's answer for *War and Peace*

§2 had no answer to "how much information is in *War and Peace*?", because there is no probability distribution over "possible novels". §3 answers it for the single object (p. 167):

- Different "reasonable" universal programming methods should give complexity estimates that differ by "hundreds of bits instead of tens of thousands".
- So "the 'complexity' of the text of 'War and Peace' can be assumed to be defined with what amounts to uniqueness".
- Guessing experiments give upper estimates of 0.9–1.4 bits per character.

With the novel's 2,882,858 characters, that puts $K(\text{War and Peace})$ at roughly 2.6–4.0 million bits. A constant of a few hundred bits is about 0.02 % of that: for an object this large, the choice of machine really does not matter.

---

## 2 · The list becomes a program

§1 stored a list, §2 stored a model. §3 stores only a **generator**: a program that, when run, prints the object.

```
PROGRAM = "for t in strings(ALPHABET, 44): if GRAMMAR.accepts(t): emit t"

K(TEXTS_44) ≤ len(PROGRAM) + len(GRAMMAR) + len(DICTIONARY)      -- megabytes, instead of 1.5·10^25 rows
            -- but running it means checking 34^44 ≈ 2.4·10^67 candidate strings

K(War and Peace) ≤ len(DECOMPRESSOR) + len(COMPRESSED_NOVEL)      -- e.g. xz: 972,044 bytes + the xz program
```

The generator for the list is tiny compared with the list, but nobody could ever run it. This is exactly the limitation Kolmogorov names in §4: some objects have a very short program that needs "a thoroughly unreal duration" to run. The complexity with a time limit, $K^t$ in [4.a], is the data engineer's choice between a **view** (short definition, computed on every read) and a **materialised view** (stored result, instant read).

---

## 3 · The first two approaches are special cases

The conditional complexity $K(y\mid x)$ from [3.f] is "the shortest program that produces $y$ when $x$ is available". Choosing what $x$ is reproduces the earlier designs for the Austerlitz sentence:

```
K(sky | TEXTS_44) ≈ 84 bits        -- program: "take item #i"        = the §1 design
K(sky | MODEL)    ≈ 59.5 bits      -- program: "decode these bits"   = the §2 design (interpolated bigram)
K(sky)            ≤ len('print("Как же я не видал прежде этого высокого неба?")') + constant
```

So §3 does not throw §1 and §2 away. An index into a list and an arithmetic code are both short programs, given the right background ($x$). What §3 adds is that the **background itself is part of the description**:

$$K(\text{novel})\lesssim K(\text{model})+K(\text{novel}\mid\text{model})$$

This two-part description explains the puzzle of the §2 example: the in-sample model reached 1.05 bits per character, but only because the model had memorised much of the novel, and its own size was not counted. Choosing the model that minimises the *sum* is the minimum description length (MDL) principle.

---

## 4 · Upper bounds on $K$(*War and Peace*) (computed)

$K$ cannot be computed, but every compressor gives an upper bound (plus the size of its decompressor):

| Description of the novel | Size | Bits per character |
|---|---|---|
| UTF-8 text | 5,142,638 bytes | 14.27 |
| zlib (gzip), level 9 | 1,380,362 bytes | 3.83 |
| xz (lzma), level 9e | 972,044 bytes | 2.70 |
| bz2, level 9 | 897,711 bytes | 2.49 |
| §2 bigram model on an unseen volume (Russian words only, model not counted) | — | 2.47 |
| Kolmogorov's guessers (p. 167) | 324,322–504,500 bytes | 0.9–1.4 |
| *Baseline:* the novel with its characters shuffled, best of zlib / xz / bz2 (bz2) | — | 5.45 |
| *Baseline:* random symbols, uniform over the novel's 181, best of zlib / xz / bz2 (bz2) | — | 7.78 |

![Upper bounds on K(War and Peace): bits per character for zlib, xz, bz2 and Kolmogorov's guessers, with the shuffled novel for comparison](../figures/compression.png)

**What this shows:**

- **Every row is an upper bound,** and the bounds disagree: bz2 beats xz on this text, and gzip is far behind. None of them is $K$.
- **Order is what the compressors use.** Shuffling the same characters keeps only their frequencies, whose entropy is 4.84 bits per character; the best compressor then needs 5.45. Random symbols over the same 181 characters cost 7.78, above the limit $\log_2 181=7.50$: random means incompressible ([4.b]).
- **Human readers are about twice as good** as the best general-purpose compressor. The gap is what Kolmogorov calls the guesser's "a priori information (about language, style, textual content)". Modern language models used as compressors close much of this gap: they are §2 models large enough to behave like §3 programs.

---

## 5 · Making it work: compressors as stand-ins for $K$

Since $K$ cannot be computed, practice replaces "shortest program" by "compressed file + decompressor". The decompressor has a fixed size, so it plays the role of Kolmogorov's constant.

```python
def C(x):                                  # compressed size in bytes: an upper bound on K(x)
    return len(lzma.compress(x))           # + size of the decompressor, a constant

def C_given(y, x):                         # ≈ K(y | x): extra bytes for y once x has been seen
    return C(x + y) - C(x)

def I_upper(x, y):                         # ≈ I_A(x:y) = K(y) − K(y | x), [3.l]
    return C(y) - C_given(y, x)            # = C(x) + C(y) − C(x + y)
```

**Why `C(x + y) − C(x)` approximates $K(y\mid x)$:** the compressor reads $x$ first. When it reaches $y$, everything it learnt from $x$ (repeated words, phrases, style) is already in its dictionary, so the extra bytes measure what is new in $y$ given $x$.

> [!IMPORTANT]
> **The replacement of $K$ by $C$ is ours, not Kolmogorov's.** The paper gives only the definition $I_A(x{:}y)=K_A(y)-K_A(y\mid x)$ (p. 166) and says that $K$ cannot be computed (p. 165). A compressor turns the definition into something that can be run, at the price of giving only estimates.

---

## 6 · How much do the volumes share? (computed)

No labels, no model, no training: only xz (lzma) and `I_upper` above, applied to the four volumes and the epilogue.

| | Bytes (xz) |
|---|---|
| the five parts compressed one by one, sizes added | 1,061,664 |
| the whole novel compressed at once | 972,044 |
| **difference: information the parts share** | **89,620** |

- **The volumes share information.** About 90 KB of names, places and phrases that a reader of volume 1 already "knows" when reading volume 2. This is $I_A$ between the volumes, estimated by a compressor.
- **It is only an estimate.** Like every compressor number on this page, it depends on what the compressor can see (section 7).

---

## 7 · Where compressors fail: Kolmogorov's own squares table (computed)

Kolmogorov's example on pp. 163–164: a table $x$ of random digits, and the table $y$ of the last digits of their squares. He computes that $y$ keeps $(\log_2 10-0.8)\,n$ bits of information about $x$. With $n=10{,}000$ digits:

| Quantity | Value |
|---|---|
| Information of $y$ about $x$, Kolmogorov's formula | 25,219 bits |
| Compressor estimate $C(x)+C(y)-C(xy)$ | 3,552 bits, only **14 %** |
| Compressor cost of $y$ given $x$ (the two tables interleaved) | 4,768 bits |
| True $K(y\mid x)$ | a one-line program: "square each digit, keep the last digit" |

> [!IMPORTANT]
> **A compressor is not $K$.** lzma finds repetitions; it cannot find rules. The relation between the two tables is a simple rule, so a few bytes of program would describe $y$ given $x$, yet lzma charges almost 5,000 bits and recovers only 14 % of the shared information. Every compressor gives only an **upper bound** on $K$, and $K$ itself cannot be computed ([3.g]).

---

## 8 · Comparison for the Austerlitz sentence

| Approach | Background available | Bits for this sentence |
|---|---|---|
| §1, no grammar | 34 equally likely symbols | 264 (6-bit code) |
| §1, grammar count | the list `TEXTS_44` | 84 |
| §2, interpolated bigram model of the novel | a probability model | 59.5 |
| §2, long context (Kolmogorov's guessers) | the reader's knowledge | 40–62 |
| §3, given the list | `TEXTS_44` as $x$ in $K(y\mid x)$ | ≈ 84, the same as §1 |
| §3, given the model | `MODEL` as $x$ | ≈ 59.5, the same as §2 |
| §3, no background | nothing | the string + a print command + a constant; xz: 132 bytes, *more* than the 81-byte UTF-8 original |

The last row is Kolmogorov's warning in practice: individual complexity is only meaningful for **large** objects. For one sentence the constant dominates; for the whole novel it is negligible (section 1).

---

## 9 · Data-engineering view

**What is stored:** only a program (or a compressed file plus a known decompressor).
**What is computed:** everything else, on every read.

| Idea from §3 | Data-engineering counterpart |
|---|---|
| shortest program for an object | a view, a generator, a user-defined function |
| $K^t$: complexity with a time limit ([4.a]) | the view vs. materialised view vs. cache decision |
| invariance theorem ([3.h]): another programming method costs only a constant | rewriting the generator in Python, SQL or Rust changes its length by roughly the size of an interpreter, not by a factor |
| $I_A(x{:}y)=K(y)-K(y\mid x)$ ([3.l]) | shared information estimated by a compressor: deduplication, near-duplicate detection, grouping documents, logs or genomes without a model |
| random = incompressible ([4.b]) | anomaly detection: data that does not compress is random, encrypted or already compressed |
| shortest description of data + model | minimum description length (MDL): choose the model that minimises "model size + data size given the model" |

---

## 10 · Limits

- **Not computable.** No program can find the shortest program in general ([3.g]); every number above is an upper bound.
- **The constant matters for small objects.** For the 45-character Austerlitz sentence, xz *grows* the 81 bytes of UTF-8 to 132 bytes; its container header alone (32 bytes for an empty file) is comparable to the information in the sentence.
- **Compressors see only some patterns.** Repetition yes, rules no: Kolmogorov's squares table in section 7.
- **Cost.** Comparing $n$ documents pairwise needs about $n^2/2$ compressions of concatenated pairs.
- **Window size.** A compressor can only use what fits in its dictionary window. lzma's window is large; gzip's is 32 KB, so gzip-based estimates of shared information break down for larger files such as whole volumes.

---

## 11 · Where §3 sits between storage and compute

| Approach | What is stored | What is computed |
|---|---|---|
| §1 Combinatorial | the list (or at least its size) | a lookup: text ↔ index |
| §2 Probabilistic | a model | encoding and decoding with the model |
| **§3 Algorithmic** | **only the shortest program** | **everything, by running the program; the optimum itself cannot be computed** |

---

## 12 · Questions for the audience

```
STEP 1  how much information is in War and Peace?  -> ≈ 2.6–4.0 million bits; the constant is noise   (p. 167)
STEP 2  replace the list by its generator          -> megabytes instead of 10^25 rows, but 10^67 steps ([4.a] K^t)
STEP 3  what is an index or a model, seen from §3? -> a short program given some background          ([3.f] K(y | x))
STEP 4  why is in-sample 1.05 bits/char cheating?  -> the model's own size was not counted          (model + data, MDL)
STEP 5  do the volumes share information?          -> yes, about 90 KB by xz                         ([3.l] I_A, estimated)
STEP 6  why does lzma miss Kolmogorov's squares?   -> compressors find repetition, not rules         (upper bound only)
```
