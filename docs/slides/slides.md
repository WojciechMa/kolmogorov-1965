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
Shannon's theory, which we met with Weaver (course reading), tells us how many bits a channel needs. Kolmogorov asks a different question: how much information is in one particular object, such as one novel or one genome? He uses War and Peace as his example, so we took him literally: we downloaded the Russian original and tried all three of his approaches on it. Our running sentence is Prince Andrei, lying wounded at Austerlitz and looking at the sky. In UTF-8 it takes 648 bits. Keep that number in mind.
Left out of the slide: 5,142,638 bytes in UTF-8; the sentence is from vol. 1, part 3, ch. XVI and has 44 letters and spaces.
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
The paper has a neat structure. Each approach defines an entropy, then defines "information that x carries about y" as entropy minus conditional entropy: the uncertainty about y before you learn x, minus the uncertainty left after. Kolmogorov writes this formula three times: equation (6) in §1, equation (10) in §2, and on p. 166 in §3, where complexity K takes the place of entropy H. Watch it return, and watch the number for War and Peace change each time.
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
Everything that follows was computed, not quoted. We downloaded the Russian original from Wikisource and wrote one small script per approach. The §2 script is a complete encoder and decoder: it turns the Austerlitz sentence into 113 bits and gets exactly the same sentence back. For §3, the "program" is simply the compressed file. All code and every number are on the site.
Script names: bigram = "bi" (two) + "gram" (a written unit): a pair of neighbouring words. A coder is an encoder plus a decoder: it turns text into bits and back, here with an arithmetic coder. algorithmic_demo.py runs the §3 experiments: compressors as upper bounds on K.
Left out of the slide: fetch_war_and_peace.py downloads the four volumes and the epilogue and strips markup and footnotes; war_and_peace_stats.py also does the alphabet and the encodings; the code sample (train the model, encode the sentence into 113 bits, decode it back, and the one-line lzma compressor).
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
The simplest idea is that information is a choice among possibilities. If there are N options, naming one costs log2 N bits. No probabilities are involved, only counting.
Why a logarithm? Take a deck of 32 cards and pick one. How many yes/no questions find it? Each question halves the options: 32 → 16 → 8 → 4 → 2 → 1, so 5 questions. The logarithm counts the halvings: log2 32 = 5. The exponential goes the other way: 2^5 = 32 options.
Information is uncertainty before minus uncertainty after. Before: 5 questions. Once someone names the card (x = a), 0 are left. So naming the card gives 5 bits.
Why the log and not N itself: independent choices should add up. A card and a coin together have 32 × 2 = 64 = 2^6 outcomes. The counts multiply, the logarithms add: 5 + 1 = 6 bits. That is formula (1).
Rounding, the last bullet: with 10 options log2 10 ≈ 3.32, but nobody can ask 3.32 questions, so a code needs 4 bits.
Kolmogorov's own example (pp. 157–158): k binary digits plus a single "2" somewhere give 2^k (k+1) words, so k + log2(k+1) bits. For k = 3: 8 × 4 = 32 words, 5 bits.
Kolmogorov stresses that none of this needs probability: "I consider it important to emphasize its logical independence of probabilistic assumptions" (p. 158). Floridi (course reading; the link is ours) says the same about data: a datum is a difference, with no probability involved (Floridi 2010, ch. 1).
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
Kolmogorov quotes one number: grammar alone leaves about 1.9 bits of freedom per character. Read backwards, that is the length of a list of all grammatical texts. For our 44-character sentence the list has about 2^83.6 rows. Imagine sender and receiver both hold that list: instead of the sentence, we send its row number, and 84 bits are enough to write any number up to 2^84. Sending the sentence itself in UTF-8 takes 81 bytes, 648 bits. Nobody can write that list out, but the novel gives real rows: Tolstoy wrote 209 sentences of exactly this length, and ours is number 73 among them. For the whole novel the count is astronomical, and that is the problem: any grammatical text of the same length gets the same number. §1 measures the set, not War and Peace.
Where the numbers come from: 1.9 is Kolmogorov's (p. 159), and 83.6 = 1.9 × 44 is plain arithmetic on it. scripts/war_and_peace_stats.py computed the 209 sentences, the position #73, the 648 bits, and the 2,671,190 Russian letters and spaces behind 2^5,075,000 (= 1.9 × 2,671,190).
If asked whether our own measurements confirm 1.9: they do not, and they measure something else. 1.9 counts all grammatical Russian texts (Ratner and Svetlova, with Ozhegov's dictionary). Our §2 model (2.47) and the best compressor (2.49) measure Tolstoy's actual text, and they are only upper bounds: they land above 1.9 because a word-pair model and a compressor are weak. Kolmogorov's guessers (0.9–1.4, p. 167) land below 1.9, as he expects: literature obeys more rules than grammar.
Left out of the slide: h = log2 N / n = 1.9 ± 0.1; 1.9 × 44 = 83.6; the whole novel is one of about 2^5,075,000 grammatical texts of its length; the sentences are shown in lower case without punctuation.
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
Does the mixed alphabet matter? Less than it looks. Adding Latin letters to Cyrillic does not double the cost: a fixed code grows with the logarithm of the alphabet, so going from 34 symbols to all 181 takes us from 6 to 8 bits per character. And the approaches deal with it differently: Kolmogorov's 1.9 is defined on Russian letters and spaces, so for §1 we counted only those; the §2 model works on Russian words; the compressors take the raw file, where the rare French accents cost little. We did not measure that last effect separately. The traps are real, though: a Russian code page cannot even store the file, and the Greek letter omicron with an accent looks exactly like a stressed Cyrillic o, so a search for the word fails.
The title shows the opposite direction: shrinking the alphabet. The 1918 spelling reform removed the letter і, so "peace" and "world" became the same word. In §1 terms, two different texts now map to one, so the count N goes down and the difference can no longer be recovered from the text: the same kind of loss as squaring in Kolmogorov's §3 example, where 2 and 8 both end in 4.
Source: docs/implementation/combinatorial.md, section 5.
Left out of the slide: the formula ⌈log2(number of symbols)⌉; Latin letters are 2.45 % of the text; the full opening line, «— Eh bien, mon prince. Gênes et Lucques ne sont plus que des apanages, des поместья, de la famille Buonaparte.»; how each approach handled the alphabet (§1 counts Russian letters and spaces only, §2 models Russian words only, §3 compressors get all 181 characters); the traps: Windows-1251 cannot store 4,284 of the characters, and 42 times a Greek ό stands where a Cyrillic о with a stress mark is meant.
-->

---

## §1 Language and poetry

![w:880 center](../figures/entropy_budget.png)

> Measuring "the information connected with creative human endeavor is of the utmost significance" (p. 160)

<!--
0:45
Here a mathematician measures poetry. Grammar leaves 1.9 bits per character: on average about 3.7 grammatical ways to go on at each character (2^1.9 ≈ 3.7). That is the writer's freedom. The style of a genre takes part of it: Kolmogorov estimates the total drops to 1.1–1.2. A strict verse form, rhymed iambic tetrameter, needs about 0.4 bits per character of this "residual entropy": metre and rhyme rule out most texts, and you need at least that much choice left to satisfy them. Kolmogorov says the cost of metre and rhyme "can be calculated rather accurately" and "it can be shown" that it is about 0.4, but the paper gives no calculation. Our reading of the logic (not in the paper): count how many texts also fit the metre and rhyme, compare with how many fit grammar alone, and take the log of the ratio per character.
A translator has even less room: the meaning of the original is fixed too. Kolmogorov: "It is only 'residual entropy' that makes it possible to translate poetry", and with 1.1–1.2 instead of 1.9 "the situation becomes remarkable both in the case of translation and in the case of original poetry" (pp. 159–160). He even apologises to "the reader of a utilitarian bent".
Also on p. 159: grammar's 1.9 is "considerably larger" than what "guessing continuations" of literary texts gives, because literary texts obey more rules than grammar. The same kind of experiment returns on p. 167 (slide 15).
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
This is Kolmogorov's own table (p. 160). Think of y as a card hidden in one of 4 places, and x as a hint. A + means "with this hint, the card can be here". Finding a card among 4 takes 2 yes/no questions: H(y) = log2 4 = 2 bits.
Hint 1 leaves all 4 places: still 2 questions, so the hint gave 0 bits. Hint 2 leaves places 1 and 3: one question left, so the hint gave 1 bit. Hint 3 leaves only place 2: no questions left, so the hint gave the full 2 bits.
Information is literally the number of questions the hint saved: I(x:y) = H(y) − H(y|x), equation (6), the formula from slide 3.
The table is a Cartesian product, Kolmogorov's own words: the relation between x and y "consists in that not all pairs (x, y) belonging to the Cartesian product X × Y are 'possible'" (p. 160). The full grid is every hint paired with every place, 3 × 4 = 12 cells; the + cells are the subset of possible pairs, U. If x and y had nothing to do with each other, every cell would be + and the hint would save nothing. Information appears exactly where the possible pairs are fewer than the full product. And for unrelated variables the counts multiply, N = N(X) · N(Y), so the bits add: log2 N = log2 N(X) + log2 N(Y). Like a database join, but §1 never builds the table: it only needs its size, or a row number.
Left out of the slide: equation (5), H(y|a) = log2 N(Y_a), where Y_a is the set of y values still possible when x = a; equation (7), H(x|x) = 0 and I(x:x) = H(x).
-->

---

## §2 Probabilistic: Shannon's version

$$H_W(x)=-\sum_x p(x)\log_2 p(x)\ \ (8)\qquad I_W(x{:}y)=H_W(y)-H_W(y\mid x)\ \ (10)$$

- §1 is the special case of equal probabilities: $H_W\le H$ (11)
- The averaged information is **symmetric** (13): mutual information

<!--
1:00
Maths slide (theory of the paper).
Add probabilities and you get Shannon's theory, a "considerably richer system". It uses the same pattern as before. The combinatorial entropy is the special case where all options are equally likely. The averaged information is symmetric: x tells you as much about y as y tells you about x.
If asked about Bayes (our link; Kolmogorov does not mention Bayes):
What is shared: p(y) plays the role of the prior, before x is known; p(y|x) is the posterior, after x is known, and Bayes' rule p(y|x) = p(x|y) p(y) / p(x) is how you get it. So I_W(x:y) = H_W(y) − H_W(y|x) measures how much uncertainty the update from prior to posterior removes. The symmetry in (13) also follows from Bayes' rule: p(x,y) can be split either way.
What is different: Bayesian inference updates beliefs about one hypothesis after one observation, and asks what to believe. Here the joint distribution is simply given (the paper does not say where it comes from), and the information is a number for the pair of variables, averaged over all possible x. It does not say what to believe, only how many bits an observation saves on average. And for a single x, the information I_W(x:y) can even be negative (slide 12): a particular observation can leave you more uncertain than before.
Left out of the slide: equation (9), H_W(y|x) = −Σ p(y|x) log2 p(y|x); equation (12), H_W(x|x) = 0 and I_W(x:x) = H_W(x); the average itself, I_W(x,y) = M I_W(x:y) = M I_W(y:x), where M is the expected value.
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
First attempt: count how often each sentence occurs. A novel is the opposite of a telegram stream: almost every sentence occurs once, so the distribution is nearly uniform and we gain a tenth of a bit. And any sentence not in the book is impossible.
Second attempt: model word pairs, and code with an arithmetic coder. Training is just counting: p(b | a) = how often word b follows word a, divided by how often a occurs (the maximum-likelihood estimate); smoothing then gives unseen pairs a small share. Trained on the first three volumes and tested honestly on the fourth, it needs 2.96 bits per character with naive smoothing and 2.47 with a better one. Smoothing matters more than the model. Why not test on volumes 1–3? Like a student: learn from the exercises, get tested on new questions. Volume 4 has new sentences but the same language and characters, so the word-pair habits carry over. Tested on text it has already seen, it reaches 1.05 – but that is because the model has partly memorised the book, and its own size was not counted. Remember that for §3.
Unseen text is hard for a counting model: 8.7 % of the words in volume 4 never occurred in volumes 1–3, and half of its word pairs never did. The backup slide "How the word-pair model was trained" shows the training in detail.
Script: scripts/bigram_coder.py.
Left out of the slide: 31,181 sentences, 29,637 distinct; the uniform value log2 29,637 = 14.86, equation (11); a sentence not in the book gets p = 0; the interpolation weight λ = 0.7; the 59.5 bits come from the interpolated model trained on the whole novel.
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
Shannon's theory is perfect for telegrams, where there are millions of similar messages and frequencies stand in for probabilities. For a single novel it makes no sense to ask about the probability distribution over all possible novels – our model had to be trained on the novel itself. Biology has the same problem. This is the gap Kolmogorov wants to close.
Left out of the slide: the combinatorial I(x:y) is never negative; the telegrams are congratulatory; our 2.47 needed a corpus, and the only corpus was the novel itself; for the roach, counting all forms ever on Earth gives "< 100 bits".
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
The shift is from ensembles to single objects: how much information is in this one object? For tiny objects such as 0110 and 1100 the question is meaningless: the constant of the programming method is larger than the objects themselves. Only large objects make sense, like Kolmogorov's squares table (the optional slide 17 shows it).
The complexity of y given x is the length of the shortest program that turns x into y. "Partially recursive" just means computable by some algorithm, perhaps one that never stops.
The first row is deliberately trivial: it is the bottom end of the scale. The point is not the program but the gap: the output is 2,000 digits long, the description of it 18 characters. Complexity measures the length of the shortest description, not the length of the object. At the other end, a random string of the same length has no description much shorter than itself: the best program just prints it. The novel sits in between: it has structure, so it compresses, but nowhere near as well as the repeat.
A compressor is only one kind of program; K allows any program, for example a model of the language plus the coded choices.
Left out of the slide: the full quote, information "conveyed by an individual object x about an individual object y"; the tiny example 0110 vs 1100; n random digits → the last digit of each square keeps about 2.5n bits; the programming method is any partially recursive (computable) function φ(p,x) = y; K = ∞ if no such p exists.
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
The obvious objection is that the answer depends on which programming language we use. A universal machine can imitate any other if you put the other machine's "name" in front of the program, and that name costs a constant number of bits. Two universal machines therefore differ by at most a constant. For War and Peace, Kolmogorov says that constant is a few hundred bits. The novel has millions of bits, so its complexity is defined "with what amounts to uniqueness" (p. 167).
Then the same pattern a third time: information equals complexity minus conditional complexity, and it is never meaningfully negative, unlike the individual §2 information. The price is that complexity cannot be computed: no procedure can tell in general whether a short program will eventually print our object. We can only bound it from above, which is what the next slide does.
(Formal: Φ(n,u) universal, φ_n(u) = Φ(n,u); A((n,q),x) = Φ(n,(q,x)); l(n,p) ≤ l(p) + C_n.)
Left out of the slide: A is a universal method and the inequality holds for every method φ; C_φ depends on neither x nor y; I_A ≥ −C; K_A(x|x) ≈ 0 and I_A(x:x) ≈ K_A(x).
-->

---

## Upper bounds on $K$(*War and Peace*)

![w:900 center](../figures/compression.png)

Compressed file + decompressor = a program that prints the novel → **upper bound** on $K$

<!--
1:15
Any compressor gives an upper bound on K: the compressed file plus the decompressor is a program that prints the novel.
- On the novel: zlib 3.83, xz 2.70, bz2 2.49 bits per character. The bounds disagree because each compressor looks for a different kind of pattern: zlib only looks back 32 KB for repeats, xz finds repeats far back in the text, and bz2 sorts the text by context, which suits natural language best. None of them is K: K cannot be computed (p. 165), so all we ever get is "K is at most this".
- Shuffle the same characters: order is gone, only letter frequencies remain, and the best compressor needs 5.45 – above the letter-frequency entropy of 4.84. Word order is what the compressors exploited.
- Random symbols over the same 181 characters: 7.78, above log2 181 = 7.50. Random means incompressible – Kolmogorov's definition of randomness at the end.
- Kolmogorov's guessers: people at Moscow State University guessed continuations of literary texts. The paper does not describe the method; the usual one (Shannon 1951, outside the paper) has the guesser name the next letter until right, and the record of guess counts is a code for the text. They reached 0.9–1.4: about twice as good as the best compressor. Rychkov reached 0.9–1.1, and "less successful guessers" suspected him of telepathy with the authors.
- Guessing appears twice in the paper. On p. 159 it is an estimate of the entropy of literary text: well below grammar's 1.9, because literature obeys more rules than grammar. On p. 167 it is an upper bound on the conditional complexity K(text | the guesser's knowledge of language, style and content). Same kind of experiment, two readings. It is not a second, independent confirmation, and p. 159 gives no number; the numbers are only on p. 167. What it shows is that one experiment can estimate both the §1/§2 quantity (entropy) and the §3 quantity (conditional complexity): Kolmogorov treats them as two views of the same thing.
So K(War and Peace) is at most roughly 2.6–4.0 million bits by the guessers' estimate; Kolmogorov's constant of a few hundred bits is about 0.02 % of that.
Script: scripts/make_figures.py (same numbers as scripts/algorithmic_demo.py).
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
A show of hands: A, B, C or D? Most of you will say B, the fire, and that is what Tolstoy wrote: "… with his back to the fire, and fell asleep at once."
The model says C, "him": 5.84 %. Then "himself" 2.88 %, "her" 2.67 %, and the fire only 0.08 %. It only sees the word "to", and after "to" Russian most often has a pronoun. You used what you know about campfires and tired soldiers: that is the a priori information in Kolmogorov's K(text | what the guesser knows).
This is not Kolmogorov's experiment. The paper does not say how his guessers worked; the usual method is letter by letter (Shannon 1951, outside the paper). Here it is one word out of four, and the wrong options are the model's own favourites, so on the ten rounds on the site the model is right only twice. Over all of volume 4 its first guess is right 11.2 % of the time (always saying «и», "and", gets 4.8 %); the real word is in its first 10 guesses 29 % of the time. The point is the same as his: the more the guesser knows, the fewer bits the text costs.
Script: scripts/make_guessing_game.py; the translation is ours.
Left out of the slide: the model, trained on volumes 1–3, sees only «к» ("to").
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
Kolmogorov defines the information x carries about y as K(y) minus K(y given x). We cannot compute K, but we can put a compressor in its place: compress x, then compress x followed by y; the extra bytes are what y adds once x is known. Applied to the novel: the five parts compressed one by one take 1,061,664 bytes, compressed together 972,044. About 90 KB are shared: names, places and phrases that a reader of volume 1 already knows when reading volume 2.
Then Kolmogorov's own large example. Squaring loses information: 2 and 8 both end up as 4, 3 and 7 both as 9. For 8 of the 10 digits one bit is lost, so about 2.5 bits per digit survive. His formula says the table of last digits of squares carries about 25,000 bits about the original 10,000 digits. lzma finds only 3,552 bits, 14 %. The relation is a rule, "square each digit and keep the last digit", a one-line program; but lzma only looks for repeated strings, and the two tables share almost none. A compressor is only an upper bound on K.
Script: scripts/algorithmic_demo.py.
Left out of the slide: the volumes compressed separately take 1,061,664 bytes, together 972,044 bytes, so they share 89,620 bytes; the full derivation I_A(x:y) = K_A(y) − K_A(y|x) ≈ C(y) − (C(xy) − C(x)); Kolmogorov's formula (log2 10 − 8/10) n = 25,219 bits (pp. 163–164).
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
This slide pulls the three approaches together. Each row is a program that prints our sentence, given some background. The §1 index is a short program given the list; the §2 code is a short program given the model. §3 adds that the background itself must be counted: K(novel) ≤ K(model) + K(novel | model). That is why the in-sample 1.05 bits was cheating.
The last row is Kolmogorov's warning: for a small object the constant dominates. xz turns 81 bytes into 132. For the whole novel the same overhead is negligible.
Numbers: scripts/war_and_peace_stats.py, bigram_coder.py, algorithmic_demo.py.
Left out of the slide: the sentence has 44 letters and spaces; the "Given" column is the background x in K(y|x); the list is of all grammatical 44-character texts; the model is the interpolated word-pair model of the novel, which saw the sentence in training; the guessers' knowledge covers language, style and content; xz turns the sentence into 132 bytes.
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
The same three approaches, seen by an engineer. §1 in its naive form stores the list and looks things up; §2 stores a model and spends CPU on coding; §3 stores only a program and recomputes everything. From 5 MB of characters we get well under 1 MB of information. The rows do not measure exactly the same thing – see the caveat column – but the order of magnitude is the point. The guessers' row is our extrapolation: Kolmogorov's 0.9–1.4 bits per character were measured on unspecified literary texts, not on this novel; we multiplied them by the novel's 2,882,858 characters (0.9 × 2,882,858 / 8 ≈ 0.32 MB, 1.4 × 2,882,858 / 8 ≈ 0.50 MB). Kolmogorov's closing remark about time limits is exactly the engineer's trade-off between a view and a materialised view.
Why is §1 so small, if the list is astronomical? 0.63 MB is the row number, not the list. The list itself has about 2^5,075,000 rows: not gigabytes, but a number with about 1.5 million digits (the observable universe has roughly 2^266 atoms). That is the Cartesian-product point from slide 9: you store an address in a table nobody builds. So the rows are not a ranking. §1 leaves out the shared list, §2 leaves out the model, and only §3 counts everything, the decompressor included. That is why its 0.90 MB is the largest and the most honest.
Are the three exclusive? No: §3 contains the other two. "Generate the list, take row i" is a program of about log2 N bits plus the description of the list; Kolmogorov says this himself at the end: if a set M can be described by a short program, "almost all members of M have complexity K(x) close to log2 N" (p. 168). "Model plus coded choices" is a program too. §3 is the most general, but it cannot be computed; §1 and §2 are the computable special cases.
Source: docs/implementation/combinatorial.md, sections 6 and 9.
Left out of the slide: the caveats per row (plain text: all characters; §1: theoretical, letters and spaces only; §2: model not counted, letters and spaces only; §3: all characters, an upper bound on K; guessers: p. 167 rates from other texts, applied to all characters); "K^t (§4) is the choice between a view and a materialised view"; "the list is the definition, not something you store".
-->

---

## §4 Conclusion: time and randomness

- **Limitation:** $K$ ignores **run time**. The §1 list generator is short but checks $34^{44}\approx2.4\cdot10^{67}$ strings
- **Plan:** $K^t(x)$, complexity with a time limit $t$
- **Randomness** = incompressibility → a "new basis for probability theory"

<!--
1:00
Maths slide (theory of the paper).
Kolmogorov ends with two pointers. First, a short program can be useless if it runs forever: the generator of our §1 list is tiny, but nobody could run it. Hence complexity with a time limit – for a data engineer, the choice between a view and a materialised view. Second, and more radically, randomness can be defined with complexity: a random sequence is one that cannot be compressed, like the random symbols on the compression slide. Probability then rests on complexity rather than the other way around.
Left out of the slide: some simple objects need "a thoroughly unreal duration" to compute; K(x) is the case without a time limit; the statement behind randomness: if a set M of N elements has a short description, almost all its members have K(x) ≈ log2 N, and these are its random members.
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
One pattern, three theories, and three answers for War and Peace. Each new approach fixes a weakness of the one before and adds a new one.
Left out of the slide: the entropy row (log2 N, −Σ p log2 p, K(y)); 2.47 is on an unseen volume; 2.49 is bz2, and the guessers reach 0.9–1.4; the other problems: individual §2 values can be negative, §3 has the constant and ignores time.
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
To sum up, Kolmogorov turns information theory from ensembles to individual objects. Weaver's line is from the course reading; Kolmogorov's view is the reverse. Like Shannon, he deliberately ignores meaning: the most "informative" string by his measure is pure noise – our random symbols beat War and Peace by a factor of three. Deacon (course reading) makes the same complaint about Shannon: what makes something information is its "aboutness", its relation to something absent – and neither measure captures that. For cognitive science, that is where it gets interesting. If perception and learning look for the simplest description of what we see, is complexity a model of understanding, or only of compression?
Left out of the slide: Weaver's words, information "relates not so much to what you do say, as to what you could say" (p. 8); the constant is waved away; Deacon: information is defined by "its relationship to something that it is not" (2012, p. 126).
-->

---

<!-- _class: lead -->
<!-- _paginate: false -->

# Thank you

Questions?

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
How the 2.47 was produced, in four steps.
Split: the novel has five parts, four volumes and an epilogue. The model learns from volumes 1–3 and is tested on volume 4, which it never sees. The epilogue is used in neither.
Count: training is nothing but counting. For every word, how often each other word follows it; that share is the probability. This is the maximum-likelihood estimate: the probabilities under which the training text is most likely.
Smooth: counting alone fails on new text. 83 % of the word pairs in the training volumes occur only once, and half of the word pairs in volume 4 never occurred in volumes 1–3 at all (sentence start and end count as words here). Plain counting gives them probability zero, and a zero costs infinitely many bits. So the model mixes 70 % word-pair estimate with 30 % plain word frequency. And 8.7 % of the words in volume 4 are new altogether: names, places, word forms. Those are spelled out letter by letter.
Test: code volume 4 with the trained model and divide the bits by the letters and spaces: 2.47 bits per character.
Script: scripts/bigram_coder.py prints all numbers on this slide.
-->
