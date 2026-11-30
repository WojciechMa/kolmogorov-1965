# Probabilistic approach in practice — from a list to a model of *War and Peace*

The §2 counterpart of [the combinatorial implementation example](combinatorial.md). It keeps the same object, *War and Peace* and its Austerlitz sentence, and shows what changes when probabilities enter: first a count column, then a real model with an encoder and decoder. The formulas are (8)–(13) and the paradox [2.b] in [the equation guide](../equations.md). All numbers were computed on the novel with [scripts/bigram_coder.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/bigram_coder.py). The §3 counterpart is [the algorithmic implementation example](algorithmic.md).

---

## 1 · Where §2 works, and where Kolmogorov says it breaks

Kolmogorov's own examples (p. 162) mark the two ends:

- **Where it works:** "bulk" information, such as a **flow of congratulatory telegrams**. There are many similar messages, the same stock phrases recur, and replacing probabilities by observed frequencies is harmless.
- **Where it breaks:** *War and Peace*. "Is it reasonable to include this novel in the set of 'possible novels,' or even to postulate some probability distribution for this set?"

The sections below try §2 on the novel anyway, using the novel itself as the corpus, and show where Kolmogorov's objection bites.

---

## 2 · Step 1: a count column over the novel's sentences

§1 treats all grammatical texts as equally likely. §2 adds a single column, how often each item occurs, and gives each item a code of length $-\log_2 p$ (its "surprise"). Applied to the novel's sentences (split at . ! ? …, lower-cased, Russian words only):

```
SENTENCE_COUNTS = [            -- War and Peace: 31,181 sentences, 29,637 distinct
    sentence               count     code length = −log2(count / 31,181)
    "сказал он"                52     9.2 bits        -- "he said"
    "что"                      31    10.0 bits        -- "what?"
    "сказала она"              30    10.0 bits        -- "she said"
    "да"                       29    10.1 bits        -- "yes"
    …
    "как же я не видал … неба"   1    14.9 bits        -- like 29,151 other sentences: seen once
    (any sentence not in the novel)  0   ∞               -- zero-frequency problem
]

H_W = −Σ p · log2 p  = 14.74 bits      -- average code length, eq. (8)
log2(29,637)       = 14.86 bits      -- eq. (11): the uniform maximum
```

**What Step 1 shows:**

- **Almost nothing is gained:** 14.74 against 14.86 bits. 29,152 of the 29,637 distinct sentences occur exactly once, so the distribution is nearly uniform. A novel is the opposite of a telegram stream: Tolstoy almost never repeats a sentence.
- **Only the stock phrases are cheap:** "he said", "she said", "yes". These are exactly the kind of repeated messages for which Kolmogorov accepts §2.
- **Every new sentence is impossible:** probability 0, an infinitely long code.
- **Data-quality note:** the most frequent "sentences" are actually single letters («е» 89 times, «а» 81), produced when abbreviations and initials are split at the full stop. They are left out of the table above.

> [!IMPORTANT]
> **Step 1 is already a model.** A count per sentence is the simplest probability model: the *empirical distribution* over whole sentences. For a novel it is nearly useless, and it cannot encode anything new. Step 2 fixes both by modelling words instead of sentences.

---

## 3 · Step 2: store a model instead of the list

Instead of one probability per sentence, store probabilities per **word**, conditioned on the previous word (a *bigram model*). A text is scored word by word with the chain rule:

$$-\log_2 p(\text{text})=-\log_2 p(w_1)-\log_2 p(w_2\mid w_1)-\log_2 p(w_3\mid w_2)-\dots$$

Each term is a conditional "surprise" in the sense of (9), and the sum is the code length. For the Austerlitz sentence, with a model trained on the whole novel and add-one smoothing (computed):

```
MODEL = word-pair counts of War and Peace          -- 47,387 word forms + end marker; stored instead of a list

ENCODE "как же я не видал прежде этого высокого неба"
    − log2 p(как | <s>)            =  7.46 bits    -- pair seen 445 times
    − log2 p(же | как)             =  9.33 bits    -- 79 times
    − log2 p(я | же)               = 11.26 bits    -- 19 times
    − log2 p(не | я)               =  7.34 bits    -- 310 times
    − log2 p(видал | не)           =  9.84 bits    -- 60 times
    − log2 p(прежде | видал)       = 13.95 bits    -- 2 times
    − log2 p(этого | прежде)       = 13.54 bits    -- 3 times
    − log2 p(высокого | этого)     = 14.56 bits    -- once: only in this sentence
    − log2 p(неба | высокого)       = 13.95 bits    -- 2 times
    − log2 p(</s> | неба)          = 13.53 bits    -- end marker: tells the decoder to stop
                                   = 114.8 bits  →  arithmetic coder writes 113 bits
```

**Why this is better than Step 1:**

- The model is much smaller than a list of sentences: one row per *observed word pair*.
- It can encode sentences that never occurred, because it combines word pairs.
- **But smoothing decides everything.** With add-one smoothing this sentence costs 114.8 bits, *more* than the 84-bit §1 index: the "+1" gives each of the 47,389 possible next tokens (47,387 word forms, the end marker and an "unknown word" slot) a share, so even a pair seen twice costs about 14 bits. A better scheme, interpolating with single-word frequencies (section 5), brings the same sentence down to **59.5 bits**.

---

## 4 · Making it work: the functions

Four pieces are needed:

1. **`tokenize`**: split the text into words and add start and end markers.
2. **`train`**: count word pairs in a corpus.
3. **`prob`**: turn the counts into $p(\text{word}\mid\text{previous word})$, smoothed so that unseen pairs are not 0.
4. **`encode` / `decode`**: an arithmetic coder that turns those probabilities into bits and back.

```python
START, END = "<s>", "</s>"

def tokenize(text):                                  # "Как же я … неба?" -> <s> как же я … неба </s>
    return [START] + words(text) + [END]             # words(): lower-cased Russian words; END tells the decoder where to stop

def train(corpus):                                   # corpus = list of sentences
    context, pairs = Counter(), Counter()
    for text in corpus:
        w = tokenize(text)
        context.update(w[:-1])                       # how often each word is followed by something
        pairs.update(zip(w[:-1], w[1:]))             # (previous, next) counts
    vocab = sorted(all words in corpus + [END])      # fixed order, shared by writer and reader
    return context, pairs, vocab                     # = THE MODEL (stored instead of the list)

def prob(nxt, prev, model):                          # p(next | previous), eq. (9)
    context, pairs, vocab = model
    return (pairs[prev, nxt] + 1) / (context[prev] + len(vocab))   # +1: unseen pairs get p > 0

def code_length(text, model):                        # ideal size = −log2 p(text), eqs. (8)–(10)
    w = tokenize(text)
    return sum(-log2(prob(b, a, model)) for a, b in zip(w, w[1:]))

def cumulative(word, prev, model):                   # word's slice of [0, 1) after prev
    lo = 0
    for v in model.vocab:
        if v == word: return lo, lo + prob(v, prev, model)
        lo += prob(v, prev, model)

def encode(text, model):                             # arithmetic coding: shrink an interval
    low, high = 0, 1
    for a, b in pairs_of(tokenize(text)):
        lo, hi = cumulative(b, a, model)
        low, high = low + (high-low)*lo, low + (high-low)*hi
    return shortest_binary_fraction_inside(low, high)        # ≈ code_length + 1 bit

def decode(bits, model):
    x, prev, out = binary_fraction(bits), START, []
    while prev != END:
        nxt = word whose cumulative(·, prev) slice contains x
        lo, hi = cumulative(nxt, prev, model)
        x = (x - lo) / (hi - lo)                     # zoom into that slice
        out.append(nxt); prev = nxt
    return " ".join(out[:-1])
```

**How arithmetic coding works, in one paragraph.** Start with the interval $[0,1)$. For each word, split the current interval into slices, one per possible next word, each as wide as that word's probability, and keep the slice of the word that actually comes next. After the last word, the interval has width $p(\text{text})$. Any binary fraction inside it identifies the text, and the shortest one needs about $-\log_2 p(\text{text})$ bits. The decoder repeats the same slicing with the same model and reads off which slice the number falls into.

---

## 5 · Run on the novel (computed)

[scripts/bigram_coder.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/bigram_coder.py) implements the functions above. Two smoothing schemes are compared: add-one (as in the pseudocode) and interpolation, which mixes the word-pair estimate with the single-word frequency, $p=0.7\,p_{\text{pair}}+0.3\,p_{\text{word}}$. Words never seen in training are spelled out letter by letter with a letter-frequency model.

The novel has five parts. The model is trained on volumes 1–3 and tested on volume 4; the epilogue is used in neither. Counts use the model's tokens (lower-case Russian words):

| Part | Sentences | Words | Letters and spaces | Distinct words |
|---|---:|---:|---:|---:|
| Volume 1 | 7,929 | 99,611 | 614,504 | 18,420 |
| Volume 2 | 8,526 | 114,806 | 687,573 | 20,002 |
| Volume 3 | 8,020 | 115,752 | 714,061 | 21,169 |
| Volume 4 | 4,770 | 69,448 | 428,131 | 14,745 |
| Epilogue | 1,936 | 33,615 | 211,989 | 8,024 |
| **Training (volumes 1–3)** | 24,475 | 330,169 | 2,016,138 | 40,151 |

| Setting | Result |
|---|---|
| **Honest test:** train on volumes 1–3 (24,475 sentences, 40,151 distinct words), test on volume 4 (4,770 sentences, 69,448 words, of which 8.7 % never occurred in volumes 1–3) | add-one: **2.96** bits per character; interpolated: **2.47** bits per character |
| **Guessing the next word** in volume 4, as in [the guessing game](guessing-game.md): the interpolated model ranks all 40,151 words it knows, and we check where the real word is | right first time: **11.2 %**; among its first 5: 22.8 %; first 10: 29.0 %; first 100: 50.6 %; median position: 94. Always guessing «и» ("and"): 4.8 % |
| **In-sample:** train and test on the whole novel | interpolated: **1.05** bits per character |
| **Austerlitz sentence**, model trained on the whole novel | add-one: 114.8 bits (coded: 113 bits, decoded back correctly); interpolated: **59.5** bits |

The 113-bit code for the sentence is:

```
01001111110010101010000111110011111111100100011011111110011110110000001001100111101101010101101100101011000010011
```

It is slightly shorter than the ideal 114.8 bits because the coder sends the shortest binary fraction inside the final interval and the decoder knows where the code ends.

**What the run shows:**

- **Smoothing alone makes a large difference.** Same counts, different smoothing: add-one costs 20 % more than interpolation on unseen text, and on the single sentence almost twice as much.
- **In-sample numbers flatter.** 1.05 bits per character in-sample against 2.47 on an unseen volume: a model trained on the whole novel has partly *memorised* it. The honest total must include the size of the model itself, and "model + data" is exactly the two-part description that §3 counts.
- **Bits and guesses measure the same thing.** The model names the next word correctly about one time in nine (11.2 %), twice as often as always saying «и» (4.8 %), the most frequent word. Half the time the real word is not even in its first 100 guesses. The 8.7 % unseen words count as misses: a model cannot name a word it has never seen. A high cost in bits per character means the same thing as a low chance of guessing right, which is why a guessing experiment can give an estimate in bits.
- **Unseen words are common.** 8.7 % of the words in volume 4 never occurred in volumes 1–3: new names, places and word forms. Without the letter-by-letter fallback each of them would have probability 0.
- **Unseen word pairs are the rule.** 83 % of the 196,013 distinct word pairs in volumes 1–3 occur only once, and 50 % of the 74,218 word pairs in volume 4 never occurred in training (sentence start and end count as words). Plain counting would give each of them probability 0; this is why smoothing decides the result.
- **The topic drifts.** The word "небо" (sky) occurs 72 times in the whole novel, 0.025 times per 1,000 characters on average. In the Austerlitz chapters (vol. 1, part 3, ch. XVI and XIX) it is 27–32 times more frequent (0.67 and 0.80 per 1,000). A model with fixed frequencies cannot follow such bursts; per-block statistics (eq. 4) can.

---

## 6 · Comparison for the Austerlitz sentence

| Approach | Model | Bits for this sentence |
|---|---|---|
| §1, no grammar | 34 equally likely symbols | 264 (6-bit code); 223.8 in theory ($44\cdot\log_2 34$) |
| §1, grammar count | $1.5\cdot10^{25}$ equally likely texts | 84 |
| §2 Step 1, sentence counts | the novel's own sentences | 14.9, but only because the sentence is *in* the novel; any new sentence: ∞ |
| §2 Step 2, bigram, add-one | word given previous word | 114.8 |
| §2 Step 2, bigram, interpolated | word given previous word | 59.5 |
| §2, long context (Kolmogorov's human guessers, p. 167) | the reader's knowledge of language, style and content | 40–62 (0.9–1.4 bits per character × 44) |

The last row is what a modern language model combined with an arithmetic coder does: the same functions as in section 4, with `prob` replaced by a neural network that conditions on the whole preceding text.

---

## 7 · Data-engineering view

**What is stored:** a model (count or probability tables) plus the compressed bitstream. Writer and reader must share the *same* model, so it has to be versioned like the dictionary in §1, but it is far smaller than the list.

**What is computed:** arithmetic coding for every word, and decoding has to run from the start of a block.

**Things to watch, and the usual fixes:**

1. **Unseen texts or words** would get an infinitely long code. The fix is smoothing (the "+1" in `prob`), or an "escape" code for unknown items; every text then pays a little.
2. **Fixed vs. adaptive model.** You can ship a trained model, or learn the statistics while coding, as zip/LZ and PPM do. Learning per block is eq. (4) again.
3. **More context means fewer bits,** going from bigrams to trigrams to a language model. But the model grows and needs more CPU, which shifts the design towards §3.
4. **Mutual information should guide the data layout.** Sorting or clustering by correlated columns lowers the conditional entropy, so the data compresses better. Examples are sort keys in Parquet and trained Zstandard dictionaries.
5. **Distribution drift.** Probabilities change with topic and time, so the model needs retraining. This is the practical form of Kolmogorov's objection to §2: where does the distribution come from? There is no "distribution of novels" for *War and Peace*. That objection is what leads into §3.

---

## 8 · What the pseudocode leaves out

- **Precision.** Real arithmetic coders work with fixed-size integers and keep rescaling the interval. Floating-point numbers lose precision after a few words, and exact fractions (as in the script) work for one sentence but are far too slow for a whole book. Production coders such as the range coder in LZMA work this way.
- **Smoothing.** "+1" (add-one smoothing) is the simplest possible scheme, and section 5 shows how costly it is. Real n-gram models use backoff or Kneser–Ney smoothing; language models replace the count tables with a neural network.
- **Unknown words.** A word not in the vocabulary needs a fallback; the script spells it out with a letter-frequency model.
- **Model versioning.** Encoder and decoder must use exactly the same model and vocabulary order, or decoding produces garbage. This is the §2 version of §1's dictionary versioning.

---

## 9 · Where §2 sits between storage and compute

| Approach | What is stored | What is computed |
|---|---|---|
| §1 Combinatorial | the list (or at least its size) | a lookup: text ↔ index |
| **§2 Probabilistic** | **a model: the output of `train`** | **`encode` / `decode`: a walk through the vocabulary for every word** |
| §3 Algorithmic | only the shortest program | everything, by running the program |

§2 sits in the middle: it stores less than §1 and computes more. Adding context moves it further towards §3.

---

## 10 · Questions for the audience

```
STEP 1  count the novel's sentences                -> 14.74 vs 14.86 bits: nothing gained         (eq. 8, 11)
STEP 2  why is a telegram stream different?        -> stock phrases repeat; Tolstoy does not       (p. 162)
STEP 3  model word pairs instead                   -> covers unseen sentences                      (eq. 9, chain rule)
STEP 4  add-one vs. interpolation                  -> 114.8 vs 59.5 bits for one sentence          (smoothing)
STEP 5  in-sample 1.05 vs unseen 2.47 bits/char    -> the model has memorised the book             (→ §3: model + data)
STEP 6  what must writer and reader share?         -> the exact same model                         (versioning)
```
