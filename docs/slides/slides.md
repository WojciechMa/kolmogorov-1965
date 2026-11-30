---
marp: true
math: katex
paginate: true
size: 16:9
title: How much information is in War and Peace? Kolmogorov (1965), Three Approaches to the Quantitative Definition of Information
style: |
  section { font-size: 26px; }
  section.small { font-size: 22px; }
  section.lead { text-align: center; justify-content: center; }
  section.lead h1 { font-size: 44px; }
  table { font-size: 0.85em; }
  blockquote { font-size: 0.95em; }
  img[alt~="center"] { display: block; margin: 0 auto; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# How much information is in *War and Peace*?

**A. N. Kolmogorov (1965), Three Approaches to the Quantitative Definition of Information**
*Problemy Peredachi Informatsii* 1(1) · Engl. reprint *Int. J. Computer Mathematics* 2 (1968), 157–168

wojciechma.github.io/kolmogorov-1965

<!-- 0:15 -->

---

## The question

> "What real meaning is there … in asking how much information is contained in *War and Peace*?"
> — Kolmogorov (p. 162)

- **The novel** (Russian original): 2,882,858 characters, 181 distinct
- **One sentence**: «Как же я не видал прежде этого высокого неба?» "How is it I did not see this lofty sky before?"
- Shannon measures a **channel**. Can anyone measure a **book**?

<!--
1:15
- Shannon (via Weaver, course reading): how many bits a **channel** needs.
- Kolmogorov: how much information is in **one object**, such as a novel or a genome.
- He uses War and Peace himself, so we took him literally: the Russian original, all three approaches.
- Running sentence: Prince Andrei, wounded at Austerlitz, looking at the sky (vol. 1, part 3, ch. XVI; 44 letters and spaces).
- In UTF-8 it takes 648 bits. Keep that number in mind.
-->

---

## Structure of the paper

1. **Combinatorial**: count the possibilities
2. **Probabilistic**: average over a distribution (Shannon)
3. **Algorithmic**: length of the shortest program (new)

Each approach is tried on the novel and on the Austerlitz sentence.
One pattern, three times: **information = entropy − conditional entropy**

$$I(x{:}y)=H(y)-H(y\mid x)\qquad\text{§1 (6), §2 (10), §3 p. 166 with }K\text{ for }H$$

<!--
0:30
Maths slide (theory of the paper).
- Each approach defines an entropy, then: information = entropy − conditional entropy.
- In words: uncertainty about y before learning x, minus what is left after.
- Three times: (6) in §1, (10) in §2, p. 166 in §3 with complexity K in place of H.
- Watch the formula return, and the number for War and Peace change.
-->

---

## How we measured it

Russian Wikisource → `data/war_and_peace_ru.txt` → one Python script per approach

| Script | Approach |
|---|---|
| `war_and_peace_stats.py` | §1 combinatorial: counting |
| `bigram_coder.py` | §2 probabilistic: word-pair model + coder |
| `algorithmic_demo.py` | §3 algorithmic: compressors as upper bounds on $K$ |

<!--
1:00
- Everything was computed, not quoted: Russian original from Wikisource, one small script per approach.
- bigram = "bi" (two) + "gram" (written unit): a pair of neighbouring words. A coder = encoder + decoder.
- The §2 script codes the Austerlitz sentence into 113 bits and decodes the same sentence back.
- algorithmic_demo.py: for §3 the "program" is the compressed file, an upper bound on K.
- All code and numbers are on the site.
-->

---

## §1 Combinatorial: count the possibilities

- $x$ takes one of $N$ values → $H(x)=\log_2 N$
- Fixing $x=a$ "removes" the entropy → information $I=\log_2 N$
- Independent variables add up: $H(x_1,\dots,x_k)=H(x_1)+\dots+H(x_k)$ (1)
- Bits needed: $I'=I$ if $I$ is a whole number, otherwise $\lfloor I\rfloor+1$

<!--
1:00
Maths slide (theory of the paper).
- Information = a choice among N possibilities; naming one costs log2 N bits. Counting only, no probabilities.
- Why a logarithm: 32 cards, each yes/no question halves them, 32 → 16 → 8 → 4 → 2 → 1: 5 questions = log2 32.
- Before: 5 questions; once the card is named (x = a): 0. Information = 5 bits.
- Independent choices add: card and coin, 32 × 2 = 64 = 2^6, so 5 + 1 = 6 bits. Formula (1).
- Rounding: 10 options → log2 10 ≈ 3.32, but a code needs 4 bits.
- Kolmogorov's example (pp. 157–158): k binary digits plus one "2" → 2^k (k+1) words; k = 3: 32 words, 5 bits.
- "I consider it important to emphasize its logical independence of probabilistic assumptions" (p. 158).
- Floridi (course reading; the link is ours): a datum is a difference, no probability needed (Floridi 2010, ch. 1).

- H(x) = log2 N: the number of yes/no questions needed to pick one of N options.
- I' = ⌊I⌋ + 1: ⌊I⌋ means "I rounded down", so plus one means "rounded up". You cannot send 3.32 binary digits, so you send 4.
-->

---

<!-- _class: small -->

## §1 on *War and Peace*: one row in a list

Ratner and Svetlova (p. 159): grammar leaves 1.9 bits per character, so there are $N\approx2^{1.9\,n}$ texts of length $n$

- **The sentence**: $N\approx2^{83.6}$ → its **row number** takes 84 bits, UTF-8 takes 648
- **Real rows**: 209 sentences of the novel have exactly 44 characters; ours is #73

| # | Sentence (sorted alphabetically) | |
|---|---|---|
| 72 | казалось николаю что говорил вид этой собаки | it seemed to Nikolai that the dog's look was saying |
| **73** | **как же я не видал прежде этого высокого неба** | **how is it I did not see this lofty sky before** |
| 74 | какое же дело сперанскому до военных уставов | what business has Speransky with army regulations |
| 75 | княжна марья вспыхнула и выбежала из комнаты | Princess Marya flushed and ran out of the room |

**§1 measures the set, not the novel**

<!--
1:30
- Kolmogorov's one number: grammar leaves 1.9 bits per character (Ratner and Svetlova, p. 159).
- Read backwards: a list of all grammatical texts. For 44 characters, 2^(1.9 × 44) = 2^83.6 rows.
- Sender and receiver share the list: send the row number, 84 bits, instead of 648 bits of UTF-8.
- Nobody can write the list, but the novel has real rows: 209 sentences of exactly 44 characters, ours is #73.
- Whole novel: one of about 2^5,075,000 texts (1.9 × 2,671,190 letters and spaces).
- The problem: every grammatical text of the same length gets the same number. §1 measures the set, not the novel.
- If asked whether we confirm 1.9: no, we measure Tolstoy's text. Our 2.47 (§2) and 2.49 (bz2) are upper bounds, above 1.9 because the tools are weak; the guessers' 0.9–1.4 (p. 167) are below it, because literature obeys more rules than grammar.
- Script: war_and_peace_stats.py.
-->

---

## §1 The alphabet is a schema decision \*

A bigger alphabet adds a **logarithm**, not a multiple:

| Alphabet | Symbols | Fixed code |
|---|---|---|
| Russian letters and space (p. 159) | 34 | 6 bits |
| everything in the novel | 181 | 8 bits |

- **French inside**: the novel opens «Eh bien, mon prince. Gênes et Lucques …»
- **The title**: «миръ» (peace) and «міръ» (world) became one word, «мир», in 1918 → **information lost**

<!--
1:00 (optional)
- A bigger alphabet adds a logarithm: 34 → 181 symbols takes a fixed code from 6 to 8 bits.
- §1 counts Russian letters and spaces only, §2 models Russian words only, §3 compressors get all 181 characters.
- Traps: Windows-1251 cannot store 4,284 of the characters; 42 times a Greek ό stands for a stressed Cyrillic о, so searches fail.
- The title: the 1918 reform removed і, so «миръ» (peace) and «міръ» (world) became «мир».
- Two texts map to one: N goes down and the difference cannot be recovered, like squaring in §3 (2 and 8 both end in 4).
- Source: docs/implementation/combinatorial.md, section 5.
-->

---

## §1 Language and poetry

![w:880 center](../figures/entropy_budget.png)

> Measuring "the information connected with creative human endeavor is of the utmost significance" (p. 160)

<!--
0:45
- Grammar leaves 1.9 bits per character: about 3.7 ways to go on at each character (2^1.9 ≈ 3.7). The writer's freedom.
- Genre style takes part of it: the total drops to 1.1–1.2.
- Rhymed iambic tetrameter needs about 0.4 bits per character of "residual entropy" to satisfy metre and rhyme.
- Kolmogorov: it "can be calculated rather accurately", but the paper gives no calculation. Our reading (not in the paper): log of the share of grammatical texts that also fit metre and rhyme, per character.
- Translation has even less room, the meaning is fixed too: "It is only 'residual entropy' that makes it possible to translate poetry" (pp. 159–160).
- He apologises to "the reader of a utilitarian bent".
- p. 159: "guessing continuations" of literary texts gives less than 1.9; it returns on p. 167 (slide 15).
-->

---

<!-- _class: small -->

## §1 Information between two variables \*

Only some pairs $(x,y)$ are possible. Information = the questions about $y$ that the hint $x$ saves:

$$I(x{:}y)=H(y)-H(y\mid x)\quad(6)$$

| $x \backslash y$ | 1 | 2 | 3 | 4 | $I(x{:}y)$ |
|---|---|---|---|---|---|
| 1 | + | + | + | + | 0 |
| 2 | + | − | + | − | 1 |
| 3 | − | + | − | − | 2 |

<!--
1:00 (optional)
Maths slide (theory of the paper).
- Kolmogorov's own table (p. 160): y = a card hidden in one of 4 places, x = a hint, + = "possible".
- H(y) = log2 4 = 2 bits.
- Hint 1: 4 places left → 0 bits. Hint 2: 2 places → 1 bit. Hint 3: 1 place → 2 bits.
- Information = questions the hint saved: I(x:y) = H(y) − H(y|x), (6), the formula from slide 3.
- "not all pairs (x, y) belonging to the Cartesian product X × Y are 'possible'" (p. 160): full grid 3 × 4 = 12 cells, the + cells are the possible pairs U.
- All cells +: unrelated variables, the hint saves nothing; the counts multiply and the bits add.
- Like a database join, but §1 never builds the table: it needs only its size.

- (5) H(y|x): the questions about y still needed after the hint, i.e. log2 of the number of + cells in that row.
- (6) column I(x:y): 2 bits minus what is left, so 2 − log2(number of + in the row).
- (7) H(x|x) = 0, I(x:x) = H(x): knowing x leaves nothing to guess about x, so x tells everything about itself. A sanity check every approach must pass.
-->

---

## §2 Probabilistic: Shannon's version

$$H_W(x)=-\sum_x p(x)\log_2 p(x)\ \ (8)\qquad I_W(x{:}y)=H_W(y)-H_W(y\mid x)\ \ (10)$$

- §1 is the special case of equal probabilities: $H_W\le H$ (11)
- The averaged information is **symmetric** (13): mutual information

<!--
1:00
Maths slide (theory of the paper).
- Add probabilities → Shannon's theory, a "considerably richer system", same pattern.
- §1 is the special case of equally likely options: H_W ≤ H (11).
- The averaged information is symmetric (13): x tells as much about y as y about x.
- If asked about Bayes (our link, not in the paper):
  - shared: p(y) is the prior, p(y|x) the posterior; I_W measures how much uncertainty the update removes;
  - different: Bayes asks what to believe after one observation; here the joint distribution is given and the number is an average. For one x it can be negative (slide 12).

- (8) H_W(x): −log2 p(x) is the surprise of outcome x in bits (rare outcomes surprise more). H_W is the average surprise, weighted by how often each outcome occurs. With N equally likely outcomes it gives log2 N back.
- (9) H_W(y|x): the same average surprise about y, but for one particular, known value of x.
- (10) I_W(x:y): how much that value of x lowers the average surprise about y. The slide 3 pattern.
- (11) H_W ≤ H: uneven probabilities make outcomes easier to guess, so the average surprise is at most log2 N. Equal only when all outcomes are equally likely.
- (12) H_W(x|x) = 0: once x is known, nothing is left to guess about x (the sanity check again).
- (13): averaged over all values of x, the information x gives about y equals the information y gives about x.
-->

---

<!-- _class: small -->

## §2 on *War and Peace*: from a list to a model

- **One probability per sentence**: Tolstoy rarely repeats a sentence → almost nothing gained (14.74 vs 14.86 bits)
- **One probability per word pair** (bigram model): trained on vols 1–3, tested on the unseen vol 4

| Model | bits per character |
|---|---|
| add-one smoothing | 2.96 |
| interpolated with word frequencies | 2.47 |
| tested on its own training text | 1.05 |

**The sentence**: 59.5 bits (§1: 84)

<!--
1:30
- One probability per sentence: 31,181 sentences, 29,637 distinct, almost all occur once → 14.74 bits vs 14.86 for equal probabilities (11). A sentence not in the book gets p = 0.
- Word pairs: training is counting, p(b | a) = how often b follows a ÷ how often a occurs.
- Train on volumes 1–3, test on unseen volume 4: learn from the exercises, get tested on new questions.
- Problem: 8.7 % of volume 4's words and 50 % of its pairs never occur in training; a plain count gives them p = 0. Smoothing fixes this:
  - add-one: add 1 to every pair count → 2.96; with 40,000 words the extra 1s take too much from the seen pairs;
  - interpolated: 70 % pair count + 30 % general word frequency → 2.47.
- Same counts, only the smoothing differs: 0.5 bits per character.
- 1.05 on its own training text: partly memorised, and the model's size is not counted. Remember this for §3.
- The sentence: 59.5 bits, interpolated model trained on the whole novel, so in-sample and optimistic (add-one: 113); §1 needed 84.
- Details: backup slide. Script: bigram_coder.py.
-->

---

## §2 The paradox and the limits

- **Paradox:** an individual $I_W(x{:}y)$ can be **negative**; only the average is "a true measure"
- **Works** for "bulk" information: a flow of telegrams
- **Fails** for one novel: what are the "possible novels"? (p. 162)
- **Fails** for the "hereditary information" of a roach

<!--
1:15
Maths slide (theory of the paper).
- An individual I_W(x:y) can be negative; only the average is "a true measure". The §1 information never is.
- Works for telegrams: millions of similar messages, frequencies stand in for probabilities.
- Fails for one novel: no distribution over "possible novels" (p. 162); our model had to be trained on the novel itself.
- Fails for the "hereditary information" of a roach; counting all forms ever on Earth gives "< 100 bits".
- This is the gap Kolmogorov wants to close.

- Why negative: I_W(x:y) for one x is uncertainty about y before minus after. If that x makes y less predictable (95/5 becomes 50/50), "after" is larger than "before" and the difference is negative. Our example on the equations page: −0.714 bits for that x, but +0.186 on average.
-->

---

<!-- _class: small -->

## §3 Algorithmic: the complexity of one object

- Information in an **individual** object (p. 163), meaningless for tiny ones
- $K_\varphi(y\mid x)$ = length of the **shortest program** that turns $x$ into $y$

$$K_\varphi(y\mid x)=\min_{\varphi(p,x)=y} l(p)$$

| Object $y$ | Its length | Shortest program we know | So $K(y)$ is |
|---|---|---|---|
| `0101…01` | 2,000 digits (0 and 1) | `print("01" * 1000)`: 18 characters | tiny: very regular |
| *War and Peace* | 2,882,858 characters | bz2 file of 897,711 bytes + the decompressor | in between |
| 2,000 coin-flip digits | 2,000 digits (0 and 1) | `print("` + the bits themselves + `")` | about its length |

<!--
1:15
Maths slide (theory of the paper).
- From ensembles to one object: how much information is in this one object?
- Meaningless for tiny objects (0110 vs 1100): the constant of the method is bigger than the object.
- K(y|x) = length of the shortest program that turns x into y. "Partially recursive" = computable by some algorithm, perhaps one that never stops; K = ∞ if no program exists.
- The table: complexity is the length of the shortest description, not of the object.
  - 0101…01: 2,000 digits, an 18-character program.
  - Coin flips: no description shorter than the bits themselves.
  - The novel: structured, so it compresses, but nowhere near as well as the repeat.
- A compressor is one kind of program; K allows any, for example a language model plus the coded choices.

- K_φ(y|x) = min l(p): φ is the programming method (the "language"). φ(p, x) = y means "run program p on input x and get y". l(p) is the length of p in bits. min means take the shortest program that does it.
-->

---

## §3 Invariance, complexity and information

The choice of programming language costs only a **constant**:

$$K_A(y\mid x)\le K_\varphi(y\mid x)+C_\varphi$$

$$K_A(y)=K_A(y\mid 1)\qquad I_A(x{:}y)=K_A(y)-K_A(y\mid x)\quad\text{(p. 166)}$$

- For *War and Peace*: "hundreds of bits instead of tens of thousands" (p. 167)
- $I_A$ is "always essentially positive" → no §2 paradox
- **Price:** $K$ "cannot be effectively calculated" (p. 165)

<!--
1:30
Maths slide (theory of the paper).
- Objection: the answer depends on the programming language.
- A universal machine imitates any other if you put the other's "name" in front of the program: a constant C_φ, independent of x and y.
- For War and Peace the constant is a few hundred bits against millions: defined "with what amounts to uniqueness" (p. 167).
- The pattern a third time: information = complexity − conditional complexity, "always essentially positive" (I_A ≥ −C), unlike §2.
- Price: K cannot be computed; we can only bound it from above (next slide).
- If asked (formal): Φ(n,u) universal, A((n,q),x) = Φ(n,(q,x)), l(n,p) ≤ l(p) + C_n.

- K_A ≤ K_φ + C_φ: the best ("universal") method A is never worse than any other method φ by more than a fixed number of bits C_φ, the cost of naming φ. The same C_φ holds for every x and y.
- K_A(y) = K_A(y|1): the complexity of y alone is the shortest program given a useless input "1", i.e. with no help.
- I_A(x:y): how many bits shorter the shortest program for y gets when x is given.
-->

---

## Upper bounds on $K$(*War and Peace*)

![w:900 center](../figures/compression.png)

Compressed file + decompressor = a program that prints the novel → **upper bound** on $K$

<!--
1:15
- Compressed file + decompressor = a program that prints the novel → upper bound on K.
- zlib 3.83, xz 2.70, bz2 2.49 bits per character: zlib looks back only 32 KB, xz finds repeats far back, bz2 sorts by context, which suits language best.
- For comparison, our control (not in the paper): the same characters shuffled cost 5.45 (letter-frequency entropy 4.84). Word order is what the compressors exploit.
- Kolmogorov's guessers (Moscow State University, p. 167): 0.9–1.4, about twice as good as bz2. Rychkov 0.9–1.1: "less successful guessers" suspected telepathy with the authors.
- The method is not in the paper; the usual one (Shannon 1951, outside the paper): name the next letter until right, and the guess counts are a code.
- Guessing appears twice: p. 159 the entropy of literary text (no number), p. 167 an upper bound on K(text | the guesser's knowledge). One experiment, two readings.
- K(War and Peace) ≤ roughly 2.6–4.0 million bits; a constant of a few hundred bits is about 0.02 % of that.
- Script: make_figures.py (same numbers as algorithmic_demo.py).
-->

---

## Your turn: guess like Kolmogorov's guessers \*

Volume 4, a sentence the model has never seen:

«Пьер подошел к костру, поел жареного лошадиного мяса, лег спиной к **…**»

*Pierre went up to the campfire, ate some fried horse meat, lay down with his back to the …*

| A | B | C | D |
|---|---|---|---|
| ней (her) | огню (the fire) | нему (him) | себе (himself) |

- Ten rounds, you against the model: **wojciechma.github.io/kolmogorov-1965/implementation/guessing-game/**

<!--
1:30 (optional)
- Show of hands: A, B, C or D? Tolstoy wrote B: "… with his back to the fire, and fell asleep at once."
- The model: "him" 5.84 %, "himself" 2.88 %, "her" 2.67 %, the fire 0.08 %. It sees only «к» ("to"), usually followed by a pronoun.
- You used what you know about campfires and tired soldiers: the a priori information in K(text | what the guesser knows).
- Not Kolmogorov's experiment: one word out of four, not letter by letter.
- The model on the ten site rounds: right twice. Over all of volume 4: first guess right 11.2 % (always «и», "and": 4.8 %); in its first 10 guesses 29 %.
- The more the guesser knows, the fewer bits the text costs.
- Script: make_guessing_game.py; the translation is ours.
-->

---

<!-- _class: small -->

## §3 Information between two objects, estimated \*

Kolmogorov's information (p. 166), with a compressor $C$ in place of $K$:

$$I(x{:}y)\approx C(x)+C(y)-C(xy)$$

- **The volumes** of the novel share about 90 KB
- **Squares table**, $n=10{,}000$ digits: theory 25,219 bits, lzma finds 3,552 (14 %)

![w:520 center](../figures/squares_mapping.png)

Compressors find **repetition**, not **rules**

<!--
1:15 (optional)
- I(x:y) = K(y) − K(y|x). With a compressor: compress x, then x followed by y; the extra bytes are what y adds.
- The five parts: separately 1,061,664 bytes, together 972,044, so they share 89,620 bytes (~90 KB): names, places, phrases.
- Squares table (pp. 163–164): squaring loses information (2 and 8 → 4, 3 and 7 → 9); for 8 of the 10 digits one bit is lost.
- Theory: (log2 10 − 8/10) n = 25,219 bits for n = 10,000; lzma finds 3,552 (14 %).
- The rule is a one-line program, but lzma only finds repeated strings. A compressor is only an upper bound on K.
- Script: algorithmic_demo.py.
-->

---

<!-- _class: small -->

## One sentence, every approach

«Как же я не видал прежде этого высокого неба?»

| Description | Given | Bits |
|---|---|---|
| UTF-8 | nothing | 648 |
| fixed 6-bit code | a 34-letter alphabet | 264 |
| §1 row number | the list of grammatical texts | 84 |
| §2 word-pair model | the model | 59.5 |
| Kolmogorov's guessers (p. 167) | the reader's knowledge | 40–62 |
| §3 xz | nothing | 1,056 |

§1 and §2 are §3 programs **given** a list or a model

<!--
1:00
- Each row is a program that prints the sentence, given some background (the x in K(y|x)).
- §1 row number: short given the list. §2 code: short given the model (which saw the sentence in training).
- §3: the background must be counted too, K(novel) ≤ K(model) + K(novel | model). That is why 1.05 was cheating.
- Last row: for a small object the constant dominates; xz turns 81 bytes into 132. For the whole novel the overhead is negligible.
- Numbers: war_and_peace_stats.py, bigram_coder.py, algorithmic_demo.py.
-->

---

<!-- _class: small -->

## What you store vs. what you compute

The whole novel, 2,882,858 characters:

| Approach | Stored | Computed | Size |
|---|---|---|---|
| plain text | the characters (UTF-8) | nothing | 5.14 MB |
| §1 combinatorial | the list of all grammatical texts | a lookup: text ↔ index | 0.63 MB |
| §2 probabilistic | a model: word-pair counts | encode / decode | 0.82 MB |
| §3 algorithmic | compressed file + decompressor | everything, on every read | 0.90 MB (bz2) |
| Kolmogorov's guessers | the reader's knowledge | the guessing | 0.32–0.50 MB |

- §1 → §2 → §3: from **storing** to **computing**
- Only §3 counts everything: §1 leaves out the list, §2 the model

<!--
1:00
- From storing to computing: §1 stores the list and looks up, §2 stores a model and codes, §3 stores a program and recomputes everything.
- 5 MB of characters → well under 1 MB.
- §1's 0.63 MB is the row number (1.9 × 2,671,190 / 8), not the list. The list has about 2^5,075,000 rows: a number with about 1.5 million digits (the observable universe has roughly 2^266 atoms).
- The guessers' row is our extrapolation: 0.9–1.4 × 2,882,858 / 8 ≈ 0.32–0.50 MB, with rates from other texts (p. 167).
- Not a ranking: §1 leaves out the list, §2 the model. Only §3 counts everything, decompressor included, so its 0.90 MB is the most honest.
- Not exclusive: §3 contains the other two. "Generate the list, take row i" is a program of about log2 N bits; p. 168: "almost all members of M have complexity K(x) close to log2 N". §1 and §2 are computable special cases.
- Source: docs/implementation/combinatorial.md, sections 6 and 9.
-->

---

## §4 Conclusion: time and randomness

- **Limitation:** $K$ ignores **run time**. The §1 list generator is short but checks $34^{44}\approx2.4\cdot10^{67}$ strings
- **Plan:** $K^t(x)$, complexity with a time limit $t$
- **Randomness** = incompressibility → a "new basis for probability theory"

<!--
1:00
Maths slide (theory of the paper).
- K ignores run time: the §1 list generator is tiny but would check 34^44 strings; some objects need "a thoroughly unreal duration".
- Plan: K^t, complexity with a time limit. For a data engineer: a view vs a materialised view.
- Randomness: a random sequence cannot be compressed (our test on the §3 page: random symbols over the novel's 181 characters stay at 7.78 bits per character).
- If a set M of N elements has a short description, almost all its members have K(x) ≈ log2 N: these are its random members.
- So probability rests on complexity, not the other way round: a "new basis for probability theory".

- 34^44: 33 Russian letters plus the space give 34 symbols for each of the 44 positions, about 2.4·10^67 strings to check.
- K^t(x): the shortest program that prints x within time t. The t is a label, not a power. More time can only make the shortest program shorter; K is the case with no time limit.
- K(x) ≈ log2 N: naming one member of a set of N costs log2 N bits. A random member has no shorter description than that.
-->

---

## Three approaches side by side

| | Combinatorial | Probabilistic | Algorithmic |
|---|---|---|---|
| Measures | a set of $N$ options | a distribution | one object |
| Information | $H(y)-H(y\mid x)$ | $H_W(y)-H_W(y\mid x)$ | $K(y)-K(y\mid x)$ |
| Probabilities? | no | yes | no |
| *War and Peace* | one of $\approx2^{5{,}075{,}000}$ texts | 2.47 bits/char | ≤ 2.49 bits/char |
| Problem | measures the set, not the novel | no distribution for a novel | uncomputable |

<!--
0:45
Maths slide (theory of the paper).
- One pattern, three theories, three answers; each fixes the previous weakness and adds a new one.
- 2.47 is on an unseen volume; 2.49 is bz2; the guessers reach 0.9–1.4.
- Other problems: individual §2 values can be negative; §3 has the constant and ignores time.

- Information row: the same recipe three times, "before" minus "after learning x". Only the measure changes: a count of options, an average surprise, or a shortest program.
- 2^5,075,000: Kolmogorov's 1.9 bits per character × the novel's 2,671,190 Russian letters and spaces ≈ 5,075,000 bits. So the novel is one of about 2^5,075,000 grammatical texts of its length.
-->

---

## Assessment and discussion

- **Reversal:** Weaver – information is what you *could* say; Kolmogorov – what *is* there
- **Strengths:** short, symmetrical; bridges maths with language, poetry and biology
- **Weaknesses:** a sketch, proofs omitted; all our numbers are upper bounds
- **Complexity ≠ meaning:** noise has *maximal* complexity

*Is "the shortest description" a good model of what a mind extracts from the world?*

<!--
1:00
- Reversal: Weaver (course reading), information "relates not so much to what you do say, as to what you could say" (p. 8); Kolmogorov: what is there in one object.
- Like Shannon, he ignores meaning: the most "informative" string is noise; in our test, random symbols cost three times as much as War and Peace (7.78 vs 2.49 bits per character).
- Deacon (course reading): information is defined by "its relationship to something that it is not" (2012, p. 126). Neither measure captures that.
- Weaknesses: a sketch, proofs omitted, the constant waved away; all our numbers are upper bounds.
- For discussion: is complexity a model of understanding, or only of compression?
-->

---

<!-- _class: lead -->
<!-- _paginate: false -->

# Thank you

Questions?

![w:220 center](../figures/qr_site.png)

Notes, code and all numbers: **wojciechma.github.io/kolmogorov-1965**

<!-- 0:00 – leave up during questions. -->

---

<!-- _class: lead -->

# Backup slides

For questions

---

<!-- _class: small -->

## §2 How the word-pair model was trained *(backup)*

| | Training: volumes 1–3 | Test: volume 4 |
|---|---|---|
| sentences | 24,475 | 4,770 |
| words | 330,169 | 69,448 |
| distinct words | 40,151 | 14,745 |
| letters and spaces | 2,016,138 | 428,131 |

**Count** how often word $b$ follows word $a$ (the maximum-likelihood estimate):

$$p(b\mid a)=\frac{\text{count}(a\,b)}{\text{count}(a)}$$

- **Smooth:** 83 % of the training pairs occur only once; in volume 4, 8.7 % of the words and 50 % of the word pairs never occurred in training. Mix in word frequency: $0.7\,p(b\mid a)+0.3\,p(b)$
- **Test:** code volume 4 with the model → **2.47** bits per character. The epilogue is not used

<!--
(backup)
- Split: five parts; learn from volumes 1–3, test on volume 4; the epilogue is unused.
- Count: how often each word follows each other word; that share is the probability (maximum likelihood: makes the training text most likely).
- Smooth: 83 % of training pairs occur once, 50 % of volume 4's pairs never occurred (sentence start and end count as words); a zero costs infinitely many bits. Mix 70 % word-pair estimate with 30 % word frequency.
- New words: 8.7 % of volume 4, spelled out letter by letter.
- Test: bits for volume 4 / letters and spaces = 2.47 bits per character.
- Script: bigram_coder.py.
-->
