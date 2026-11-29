# Combinatorial approach in practice — *War and Peace* as one row in a list

A concluding example for §1 of Kolmogorov (1965): what it would mean to *implement* the combinatorial approach, and what a data engineer would do with the result. It builds on Ratner and Svetlova's estimate (p. 159), explained in [the equation guide](../equations.md) under entry [1.f]. The §2 counterpart is [the probabilistic implementation example](probabilistic.md), the §3 counterpart [the algorithmic implementation example](algorithmic.md).

The running object of all three examples is the paper's own test case, Tolstoy's *War and Peace* (pp. 162 and 167). The text is the Russian original from the 90-volume *Complete Works* (vols. 9–12, 1928–1958), downloaded from Russian Wikisource with [scripts/fetch_war_and_peace.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/fetch_war_and_peace.py); the novel is in the public domain. Numbers in this file were computed with [scripts/war_and_peace_stats.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/war_and_peace_stats.py) unless marked *illustrative*. English glosses of Russian sentences are our own.

---

## 1 · The object: one novel and one sentence

| | |
|---|---|
| **The novel** | four volumes and an epilogue: 2,882,858 characters, 5.14 MB in UTF-8 |
| **The sentence** | «Как же я не видал прежде этого высокого неба?», "How is it I did not see this lofty sky before?" Prince Andrei, lying wounded on the field of Austerlitz (vol. 1, part 3, ch. XVI) |
| **Its length** | 45 characters; 44 letters and spaces |

Kolmogorov's question is: "What real meaning is there … in asking how much information is contained in *War and Peace*?" (p. 162). This file answers it the §1 way, by counting.

---

## 2 · From Ratner and Svetlova's number to a list

Kolmogorov reports one number: for grammatically correct Russian texts built from the words of Ozhegov's dictionary,

$$h=\frac{\log_2 N}{n}=1.9\pm0.1\text{ bits per character}$$

where $N$ is the number of such texts of length $n$ (counted in "symbols including spaces"). Read backwards, this says how long the list of all such texts is:

$$N\approx2^{1.9\,n}$$

For the Austerlitz sentence, $n=44$, this gives $N\approx2^{83.6}\approx1.5\cdot10^{25}$ texts, somewhere between $7\cdot10^{23}$ and $3\cdot10^{26}$ for $h$ between 1.8 and 2.0. That is only about $6\cdot10^{-43}$ of all $34^{44}$ strings over the 33 Russian letters plus the space. Kolmogorov reports only the estimate of $N$, not a list or the method behind it.

---

## 3 · The list (pseudocode) — with real rows

Nobody can write out $10^{25}$ rows. But the novel itself supplies real ones: Tolstoy wrote **209 distinct sentences that are exactly 44 letters and spaces long** (lower-cased, punctuation removed, which is how Ratner and Svetlova count). They form a tiny subset of the full list. Sorted alphabetically, the Austerlitz sentence is number 73 of the 209.

```
TEXTS_44 = all grammatical Russian texts of 44 letters+spaces      -- N ≈ 1.5·10^25 rows; cannot be listed

TOLSTOY_44 = TEXTS_44 WHERE appears_in("War and Peace")            -- 209 rows, sorted:
      0: "а ведь это братцы другой пожар сказал денщик"  -- "but that's another fire, lads," said the orderly
      1: "а ежели ничего не остается кроме как умереть"  -- "and if nothing is left but to die"
      2: "а им некуда деваться я знаю что вы позволите"  -- "they have nowhere to go; I know you will allow it"
      …
     72: "казалось николаю что говорил вид этой собаки"  -- "it seemed to Nikolai that the dog's look was saying"
     73: "как же я не видал прежде этого высокого неба"  -- "how is it I did not see this lofty sky before"
     74: "какое же дело сперанскому до военных уставов"  -- "what business has Speransky with army regulations"
     75: "княжна марья вспыхнула и выбежала из комнаты"  -- "Princess Marya flushed and ran out of the room"
      …
    208: "я слышала что ее сватали за молодого ростова"  -- "I heard she was being matched with young Rostov"

N = COUNT(TEXTS_44)  ≈ 1.5·10^25      -- Tolstoy used 209 of them
H = LOG2(N)          ≈ 83.6 bits
h = H / 44           ≈ 1.9 bits per character
```

The combinatorial definitions map directly onto the list: $H=\log_2 N$ is "log of the row count", and a text can be transmitted by sending its **row index in `TEXTS_44`**, which needs $\lceil\log_2 N\rceil=84$ bits. Its exact position there is unknown, because the full list cannot be built.

---

## 4 · Storing one sentence: how many bits for the Austerlitz sentence

| Representation | Bits | Example representation | Note |
|---|---|---|---|
| Plain text (the value itself) | — | `Как же я не видал прежде этого высокого неба?` | 45 characters: 36 letters, 8 spaces, 1 question mark. The number of bits depends on the encoding, see the rows below |
| UTF-16 | 720 | `1A 04 30 04 3A 04 20 00 36 04 35 04 20 00 4F 04 …` | 90 bytes, 2 per character (К = U+041A, stored little-endian as `1A 04`). The in-memory string format of Java, C#, JavaScript and the Windows API |
| UTF-8 | 648 | `D0 9A D0 B0 D0 BA 20 D0 B6 D0 B5 20 D1 8F 20 D0 BD D0 …` | 81 bytes: 2 per Cyrillic letter, 1 per space and for "?". The usual format for files and databases |
| 1-byte Cyrillic code page (Windows-1251) | 360 | `CA E0 EA 20 E6 E5 20 FF 20 ED E5 20 E2 E8 E4 E0 EB 20 EF F0 E5 E6 E4 E5 20 FD F2 EE E3 EE 20 E2 FB F1 EE EA EE E3 EE 20 ED E5 E1 E0 3F` | 45 bytes, 1 per character. Works for this sentence, but not for the whole novel (section 5) |
| Fixed 6-bit code (34 symbols) | 264 | `001100 000001 001100 000000 001000 000110 000000 100001 …` | own alphabet table: space = 0, а = 1, …, я = 33, so к = 12. The "?" is not in the 34-symbol alphabet and is dropped |
| 9 word IDs | 144 | `[13874, 9861, 47229, 19727, 3381, 30876, 47171, 5954, 19733]` | real positions in the sorted list of the novel's 47,387 word forms; 16 bits each |
| **Row index into `TEXTS_44`** | **84** | an 84-bit number | the §1 optimum when all grammatical texts are treated as equally likely; the actual value is unknown |
| §2: bigram model of the novel | 59.5 | see the §2 example | computed with a model trained on the whole novel (so the sentence was seen in training); frequent word pairs get short codes |
| Kolmogorov's guessers (p. 167) | 40–62 | — | 0.9–1.4 bits per character × 44 |

All byte strings, bit strings and word IDs are computed from the actual sentence.

> [!WARNING]
> **Word forms vs. headwords.** Russian inflects: "высокого" is a form of the headword "высокий". The novel alone uses 47,387 different word *forms*, which just fits into 16 bits ($2^{16}=65{,}536$). A dictionary of all Russian word forms is far larger, and each ID would need more bits.

---

## 5 · The whole novel: the alphabet is a schema decision

Before anything can be counted, the alphabet has to be fixed. Kolmogorov's 1.9 bits per character counts Russian letters and spaces only. The real text looks like this:

| Characters | Count | Share |
|---|---|---|
| Cyrillic letters | 2,223,026 | 77.11 % |
| spaces and line breaks | 459,477 | 15.94 % |
| punctuation and other symbols | 128,055 | 4.44 % |
| Latin letters (mostly French) | 70,499 | 2.45 % |
| digits | 1,801 | 0.06 % |
| **distinct characters** | **181** | a fixed code needs 8 bits, not 6 |

**What a data engineer would notice:**

- **The novel opens in French.** Its first line is «— Eh bien, mon prince. Gênes et Lucques ne sont plus que des apanages, des поместья, de la famille Buonaparte.», with one Russian word inside (vol. 1, part 1, ch. I). The 2.45 % Latin letters match the 2.52 % French text elements reported in the literature.
- **A Cyrillic code page loses data.** Windows-1251 cannot encode 4,284 characters of the novel: the French accents (é 1,011 times, à 383, è 303, …) and 1,948 combining stress marks that this edition prints (что́). Choosing an encoding is choosing a schema.
- **Homoglyphs.** 42 times the digitised text contains the Greek letter ό where a Cyrillic о with a stress mark is meant: same look, different code, so a search for the Cyrillic word fails.
- **Old letters survive.** Pre-1918 і/І occur 26 times, in quoted historical documents.

**The §1 number for the whole novel.** The novel has 2,671,190 Russian letters and spaces. An index into the list of all grammatical texts of that length would need about $1.9\times2.67$ million bits $\approx0.63$ MB, against 5.14 MB in UTF-8. But that number only says that the novel is one of roughly $2^{5{,}075{,}000}$ grammatical Russian texts of its length. **§1 measures the set, not the novel**, which is exactly Kolmogorov's complaint and the reason for §2 and §3.

### The title: «мир», peace or world?

In modern Russian «мир» means both "peace" and "world". Before the 1918 spelling reform these were two different words: «миръ» (peace) and «міръ» (world, society). All editions published in Tolstoy's lifetime are titled «Война и миръ», and Tolstoy wrote the title in French as «La guerre et la paix». The reading "War and the World" is a well-known legend, usually traced to a misprint (Russian Wikipedia, article «Война и мир», section «Споры о названии»).

In the modern-spelling text the novel uses forms of «мир» 200 times, and the spelling alone can no longer tell which meaning is intended. **Data-engineering lesson:** the 1918 reform shrank the alphabet (і, ѣ, ѳ, ѵ were removed). Fewer symbols make each character cheaper, but one distinction became unrecoverable from the text: a **lossy schema migration**.

---

## 6 · Storing the whole novel: all three approaches in one table

| Representation | Size | Note |
|---|---|---|
| UTF-16 | 5.77 MB | in-memory strings (Java, C#, JavaScript) |
| UTF-8 | 5.14 MB | files and databases |
| Windows-1251 | fails | 4,284 characters cannot be encoded |
| 16-bit word IDs | 0.87 MB | 433,232 Russian words; punctuation, capitals and French are lost |
| **§1: index into the list of all grammatical texts** | **≈ 0.63 MB** | theoretical: 1.9 bits × 2.67 million letters and spaces; the list cannot be enumerated |
| **§2: bigram model trained on volumes 1–3** | **≈ 0.82 MB** | 2.47 bits per character on unseen text, Russian words only, plus the model itself ([§2 example](probabilistic.md)) |
| **§3: bz2 / xz compressors** | **0.90 / 0.97 MB** | the full text including French and punctuation; upper bounds on $K$ ([§3 example](algorithmic.md)) |
| Kolmogorov's guessers (p. 167) | 0.32–0.50 MB | 0.9–1.4 bits per character × 2,882,858 characters; our extrapolation, since the paper's rates come from other literary texts |

The rows do not measure exactly the same thing (alphabets differ, and the §2 figure excludes the model), but the order of magnitude is the point: from 5 MB of characters down to well under 1 MB of information.

---

## 7 · Read/write designs and their trade-offs

| Design | Write (encode) | Read (decode) | Main cost / risk |
|---|---|---|---|
| **A. Materialised list + hash map** | look up text → index | `TEXTS[index]` | Impossible for `TEXTS_44` ($10^{25}$ rows). Feasible for the novel's own 32,439 sentences, but almost every sentence occurs once, so nothing is saved |
| **B. Fixed-width 84-bit codes** | as in A | sentence $k$ starts at bit offset $84k$ | Instant random access, but no gain from frequency |
| **C. Variable-length codes (§2)** | entropy coder | sequential decoding | Smaller on average, but random access needs block offsets or an index |
| **D. No stored list, only rules (§3)** | compute the rank from the grammar by counting completions of each prefix | compute the text back from its rank | Almost no storage, but CPU on every read and write. View vs. materialised view: $K$ vs. $K^t$ |
| **E. Per-block dictionaries (eq. 4)** | each volume keeps its own statistics | decode volume by volume | Each volume can be read on its own, but compressing the volumes separately costs **9 % more** than compressing the novel as a whole (1,061,664 vs. 972,044 bytes with xz, computed in the §3 example) |

**Operational pitfalls:**

- **Unstable IDs.** The word IDs in section 4 are positions in an alphabetically sorted vocabulary. Adding one new word shifts every ID after it, so all stored codes break. Append-only IDs fix this, but you lose sort order. The alternative is to version the dictionary.
- **Hashing instead of indexing.** Hash collisions only become rare at about $2\log_2 N\approx168$ bits (the birthday bound), twice the 84-bit index.
- **Validation on write ("is this text grammatical?").** An exact set is impossible at $10^{25}$ rows. A parser for the grammar is small but slower. A Bloom filter is small, but allows occasional false positives.
- **Encoding and homoglyphs** (section 5): a code page that cannot hold the data, and characters that look alike but are not.

**A practical design:**

1. Dictionary-encode the words with stable, append-only IDs.
2. Store texts as sequences of word IDs in column blocks, with entropy coding per block (C + E).
3. Keep punctuation, capitals and foreign text in a side channel, and the grammar as a validator, not as a stored list (D).

This sits between §1 (a fixed index) and §2 (frequency-aware codes). It also shows the paper's lesson: the full list is the *definition*, not something you store.

---

## 8 · Performance improvements against a baseline

Baseline: **the novel as one UTF-8 text column**, 5.14 MB.

| Improvement | Storage | What gets faster | Price |
|---|---|---|---|
| **1. Narrower character encoding** (1-byte code page or 6-bit packing) | 2.88 MB / 2.16 MB (−44 % / −58 %) | less I/O per scan, more rows per cache line | **breaks on this text**: 4,284 characters do not fit Windows-1251, and 6-bit packing has room for neither French nor punctuation. Needs an escape mechanism |
| **2. Word dictionary encoding** | 0.87 MB (−83 %) | comparisons, joins and grouping on integers instead of strings; word search becomes an integer lookup | the dictionary must be kept and versioned; punctuation, capitals and French need a side channel |
| **3. Whole-text index** (§1) | ≈ 0.63 MB (theoretical) | "are these texts equal?" becomes a single integer comparison | needs an enumerable list, which does not exist for open-ended text; only works for closed sets |
| **4. Fixed-width codes** | as in #3 | instant random access at a computed offset; easy to process with vectorised (SIMD) operations | no gain from frequency |
| **5. Entropy coding** (§2) | ≈ 0.82 MB + model | the least I/O and network traffic | decoding is sequential; random access needs block offsets |
| **6. Per-block dictionaries and statistics** (eq. 4) | +9 % compared with one block | each block can be read alone; min/max values or Bloom filters per block let queries skip whole blocks | a header and duplicated statistics per block |
| **7. Compute instead of store** (§3) | almost 0 | nothing; the list never has to be written | CPU work on every read and write. A cache for frequent texts (LRU) is a hybrid: a materialised view of the hot part only. This is the $K$ vs. $K^t$ trade-off |
| **8. Bloom filter in front of validation** | a few MB | rejects most invalid texts in memory, without running the parser | occasional false positives, which still need the parser |
| **9. Append-only dictionary** | unchanged | writes never trigger re-encoding of existing data | IDs lose alphabetical order, so range queries by text need a separate index |

**How this maps onto the paper:**

- **Improvements 1–4** apply §1: fewer bits by counting the possibilities.
- **5 and 6** apply §2: fewer bits by using how often things occur.
- **7** applies §3: no stored data at all, only the rule, paid for in computing time.
- **The trade-off:** every gain in storage costs something in random access, CPU time, robustness to unexpected characters, or how easily the data can be updated.

---

## 9 · Storage vs. compute across the three approaches

Each approach has a natural implementation, and the three sit at different points between storing and computing:

| Approach | Natural implementation | What is stored | What is computed | Data-engineering analogue |
|---|---|---|---|---|
| §1 Combinatorial | the set of admissible messages; send the index | the whole list (or at least its size) | a lookup: text ↔ index | lookup table, materialised table |
| §2 Probabilistic | a probability model plus an entropy coder | a model: frequency tables, n-gram counts, model weights | encoding and decoding with the model | statistics + codec (Huffman, arithmetic coding, Parquet encodings) |
| §3 Algorithmic | the shortest program that produces the object | only the program | everything: run the program to regenerate the object | view, generator, UDF |

**Our reading.** In its naive form, the combinatorial approach is the most **storage-heavy**: it defines information through an explicitly given set, and the obvious implementation stores that set. §3 is the opposite extreme: it stores the least and computes the most, with $K$ itself not computable at all. §2 is in between.

**The nuance.** Counting does not strictly require storing. $N$ can often be *computed* by combinatorics without listing anything: Kolmogorov's $2^k(k+1)$ words in [1.d], or the multinomial count behind $\log_2 N\sim nh$ in [1.e]. Ranking and unranking can likewise be computed from the grammar (design D). So the combinatorial approach is storage-based in its *naive implementation*, not in its definition. Kolmogorov's own closing remark about $K^t$ (§4) states the general point: a short description is only useful if it can be run in reasonable time.

---

## 10 · Questions for the audience

```
STEP 1  send INDEX instead of TEXT                    -> 84 bits instead of 648       (§1: log2 N)
STEP 2  which alphabet do we count in?                -> French, stress marks, ό vs о, миръ vs міръ
STEP 3  what does 0.63 MB tell us about this novel?   -> nothing: it measures the set  (→ §2, §3)
STEP 4  frequent words get shorter codes              -> fewer bits on average        (§2: Shannon)
STEP 5  store only the grammar + dictionary           -> shortest description         (§3: Kolmogorov)
STEP 6  ...but how long does decoding take?           -> storage vs. compute          (§4: K^t)
```
