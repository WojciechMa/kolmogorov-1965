# Guess the next word: Kolmogorov's guessers, your turn

Kolmogorov estimated how much information a literary text carries by asking people to guess how it goes on. This page lets you play a simplified version on *War and Peace* and compares you with the §2 word-pair model from [the probabilistic implementation example](probabilistic.md).

---

## 1 · What the paper says

Guessing appears twice in the paper:

- **p. 159:** grammar alone leaves 1.9 bits per character, which is "considerably larger than the upper estimate for the 'entropy of literary texts' that can be obtained by various methods of 'guessing continuations'". No number is given there.
- **p. 167:** "Experiments on guessing continuations of literary texts make it possible to obtain an upper estimate for the conditional complexity in the presence of a given consumption of 'a priori information' (about language, style, textual content) available to the guesser." At Moscow State University the estimates "fluctuated between 0.9 and 1.4" bits per character, and N. G. Rychkov's estimates of 0.9–1.1 "have led less successful guessers to suggest that [he] telepathically communicated with the authors of the texts".

In §3 terms, the guesser's knowledge is the $x$ in $K(y\mid x)$: the complexity of the text $y$ given what the reader already knows.

> [!IMPORTANT]
> The paper does not describe how the guessing was done: not the unit (letters or words), not the texts. The usual method is Shannon's (1951, outside the paper): the guesser names the next **letter** until right, and the record of how many guesses each letter took is a code for the text.

---

## 2 · How this game differs

Guessing Russian letters is hard if Russian is not your language, so this game is simpler:

- Each round shows the start of a real sentence from **volume 4**, with an English translation.
- You choose the next word from **four options**: the word Tolstoy wrote, and the three words the bigram model finds most likely (at least three letters long). The wrong options are therefore plausible to the model.
- The model, trained on **volumes 1–3 only**, plays the same rounds. It never saw volume 4, and it only sees the previous word. It does not choose from the list: it ranks all 40,151 words it knows, and its first choice is its guess. After each round you see that guess and where the real word was on its list.
- The answer is checked against the novel itself, not against the model.

The result is a score, not bits per character, so it cannot be compared with Kolmogorov's 0.9–1.4. It shows the idea behind his numbers instead: the more a guesser knows about language, people and stories, the better the guesses.

> [!TIP]
> You do not need Russian. The English translation of the context is usually enough to beat a model that sees one word.

---

## 3 · Play

<div id="guessing-game" class="guessing-game">
<p>The game needs JavaScript.</p>
</div>

---

## 4 · How the rounds were made

- The ten sentence starts were picked by hand from random positions in volume 4. Rounds that only test grammar (for example the gender of «свой» against «свою», both "his") were skipped.
- The wrong options and all model probabilities come from [scripts/make_guessing_game.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/make_guessing_game.py), which uses the interpolated model ($\lambda=0.7$) of [scripts/bigram_coder.py](https://github.com/WojciechMa/kolmogorov-1965/blob/main/scripts/bigram_coder.py) and checks every excerpt against the text.
- The translations and glosses are ours.

> [!WARNING]
> The wrong options are the model's own favourites among words of three or more letters, so the model's best option is usually its free guess. When its free guess is a short word such as «и» ("and") or «не» ("not"), the best option is the next word on its list. The model counts as right only when its free guess is the real word. On these ten rounds that happens twice; in the other rounds the real word is between number 3 and number 24,762 on its list. Over all 69,448 words of volume 4 the free guess is right 11.2 % of the time, and the real word is among its first 10 guesses 29.0 % of the time (see [the probabilistic implementation example](probabilistic.md)). The ten rounds are hand-picked, so they are a demonstration, not a measurement.
