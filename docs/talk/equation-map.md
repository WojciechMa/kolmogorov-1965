# Equations in the talk and in Homework 1

Every equation from [the equation guide](../equations.md), in the order of the paper, with where it appears in [the slides](https://wojciechma.github.io/kolmogorov-1965/slides/) and whether Homework 1 of the course uses it. The homework questions are only referenced by number; no solutions are given here.

How to read the columns:

- **Slide**: the slide number in the current deck; "notes" means only in the speaker notes; "–" means not in the talk. B1 is the backup slide.
- **Name in notes**: whether the speaker notes name or explain the equation, so the presenter can say what it is. "yes" = named or explained in words; "formula only" = the formula is there but not its name; "no" = absent.
- **Homework**: the question that uses it; "≈" means the same idea in another setting (for example the probabilistic version of a combinatorial formula).
- **Definition**: a standard reference for the concept; the step-by-step explanation is always in [the equation guide](../equations.md).

> [!IMPORTANT]
> The homework uses the **§2 probabilistic** equations: (8), (9), (10), (11), [2.a], (13), plus (1) for independence. In the talk these are on slide 10 and in its notes; the combinatorial versions on slides 5 and 9 are their special case for equally likely outcomes.

## §1 Combinatorial (pp. 157–161)

| Eq. | Formula | Name | Slide | Name in notes | Homework | Definition |
|---|---|---|---|---|---|---|
| [1.a] | $H(x)=\log_2 N$ | Hartley entropy | 5 | yes (as "naming one of N costs log2 N bits"; the name Hartley is not used) | 1b, 1d | [Hartley function](https://en.wikipedia.org/wiki/Hartley_function) |
| [1.b] | $I=\log_2 N$ | Information from fixing a value | 5 | yes (the 32-card example) | 1d | [Hartley function](https://en.wikipedia.org/wiki/Hartley_function) |
| (1) | $H(x_1,\dots,x_k)=H(x_1)+\dots+H(x_k)$ | Additivity for independent variables | 5 | yes ("the counts multiply, the logarithms add") | 1c | [Joint entropy](https://en.wikipedia.org/wiki/Joint_entropy) |
| [1.c] | $I'=I$ or $\lfloor I\rfloor+1$ | Whole binary digits (rounding up) | 5, 7 | yes | – | [Floor and ceiling](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions) |
| [1.d] | $2^k(k+1)$, $I=k+\log_2(k+1)$ | Worked example: $k$ digits plus one "2" | notes 5 | yes | – | equation guide |
| (2) | $p_r=s_r/n$ | Relative letter frequency | – | no (only on the removed backup slide) | ≈ 2b·a | [Relative frequency](https://en.wikipedia.org/wiki/Frequency_(statistics)) |
| (3) | $\chi=-\sum p_r\log_2 p_r\le h$ | Empirical (frequency) entropy | – | no (only on the removed backup slide) | ≈ 2b·b | [Entropy](https://en.wikipedia.org/wiki/Entropy_(information_theory)) |
| [1.e] | $\log_2 N\sim nh$ | Number of messages of length $n$ | 6 | yes ("read backwards, that is the length of a list") | – | [Typical set](https://en.wikipedia.org/wiki/Typical_set) |
| (4) | $\chi\ge\frac1n\sum n_i\chi_i$ | Splitting a message into segments | – | no | – | [Concave function](https://en.wikipedia.org/wiki/Concave_function) |
| [1.f] | $h=\log_2 N/n=1.9$ | Entropy of Russian per character | 6, 8 | yes | – | [Entropy rate](https://en.wikipedia.org/wiki/Entropy_rate) |
| [1.g] | $(a,y)\in U$ | Set of possible pairs (relation) | notes 9 | yes ("Cartesian product", "the subset of possible pairs, U") | – | [Binary relation](https://en.wikipedia.org/wiki/Binary_relation) |
| (5) | $H(y\mid a)=\log_2 N(Y_a)$ | Combinatorial conditional entropy | notes 9 | yes | ≈ 2c·b | [Conditional entropy](https://en.wikipedia.org/wiki/Conditional_entropy) |
| (6) | $I(x{:}y)=H(y)-H(y\mid x)$ | Combinatorial information of $x$ about $y$ | 3, 9 | yes ("the number of questions the hint saved") | ≈ 2d | [Mutual information](https://en.wikipedia.org/wiki/Mutual_information) |
| (7) | $H(x\mid x)=0$, $I(x{:}x)=H(x)$ | Self-information check | notes 9 | formula only | – | equation guide |

## §2 Probabilistic (pp. 161–162)

| Eq. | Formula | Name | Slide | Name in notes | Homework | Definition |
|---|---|---|---|---|---|---|
| (8) | $H_W(x)=-\sum_x p(x)\log_2 p(x)$ | Shannon entropy | 10 | yes ("Shannon's theory") | **1b, 2a, 2b·b** | [Entropy](https://en.wikipedia.org/wiki/Entropy_(information_theory)) |
| (9) | $H_W(y\mid x)=-\sum_y p(y\mid x)\log_2 p(y\mid x)$ | Conditional entropy for one value of $x$ | notes 10 | formula only (the words "conditional entropy" are on slide 3) | **2c·b** | [Conditional entropy](https://en.wikipedia.org/wiki/Conditional_entropy) |
| (10) | $I_W(x{:}y)=H_W(y)-H_W(y\mid x)$ | Probabilistic information | 10 | yes (Bayes note: prior to posterior) | **2d** | [Mutual information](https://en.wikipedia.org/wiki/Mutual_information) |
| (11) | $H_W\le H$, equal for uniform | Uniform distribution maximises entropy | 10 | yes ("the special case where all options are equally likely") | **2a** | [Maximum entropy distribution](https://en.wikipedia.org/wiki/Maximum_entropy_probability_distribution) |
| (12) | $H_W(x\mid x)=0$, $I_W(x{:}x)=H_W(x)$ | Self-information check | notes 10 | formula only | – | equation guide |
| [2.a] | $M\,H_W(y\mid x)$, $M\,I_W(x{:}y)$ | Expected (averaged) values | notes 10 | yes ("averaged over all possible x") | **2c·b** | [Expected value](https://en.wikipedia.org/wiki/Expected_value) |
| (13) | $I_W(x,y)=M\,I_W(x{:}y)=M\,I_W(y{:}x)$ | Mutual information (symmetric) | 10 | yes ("symmetric"; the words "mutual information" only on the slide) | **2d**, 1c | [Mutual information](https://en.wikipedia.org/wiki/Mutual_information) |
| [2.b] | $I_W(b{:}y)<0$ possible | Negative-information paradox | 12 | yes | 2d (one condition vs. the average) | [Pointwise mutual information](https://en.wikipedia.org/wiki/Pointwise_mutual_information) |

## §3 Algorithmic (pp. 163–167)

| Eq. | Formula | Name | Slide | Name in notes | Homework | Definition |
|---|---|---|---|---|---|---|
| [3.a] | $\iint P_{xy}\log_2\frac{P_{xy}}{P_xP_y}$ | Mutual information, continuous variables | – | no | – | [Mutual information](https://en.wikipedia.org/wiki/Mutual_information) |
| [3.b] | $(\log_2 10-\frac{8}{10})\,n$ | Example: last digits of squares | 17, notes 13 | yes | – | equation guide |
| [3.c] | $\lvert I_{A_1}-I_{A_2}\rvert\le C$ | Definition only up to a constant | 14 | yes | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [3.d] | $l(n(x))\le l(x)+C$ | Binary names of objects | – | no | – | [Gödel numbering](https://en.wikipedia.org/wiki/G%C3%B6del_numbering) |
| [3.e] | $\varphi(p,x)=y$ | Programming method | notes 13 | yes ("partially recursive") | – | [General recursive function](https://en.wikipedia.org/wiki/General_recursive_function) |
| [3.f] | $K_\varphi(y\mid x)=\min l(p)$ | Relative (conditional) complexity | 13 | yes | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [3.g] | $n(v)=\Psi[n(u)]$ | Computable functions on objects | – | no | – | [Computable function](https://en.wikipedia.org/wiki/Computable_function) |
| [3.h] | $K_A(y\mid x)\le K_\varphi(y\mid x)+C_\varphi$ | Invariance theorem | 14 | yes (explained; "invariance" only in the title) | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [3.i] | $A((n,q),x)=\Phi(n,(q,x))$ | Proof via a universal machine | notes 14 | yes | – | [Universal Turing machine](https://en.wikipedia.org/wiki/Universal_Turing_machine) |
| [3.j] | $\lvert K_{A_1}-K_{A_2}\rvert\le C$ | Two optimal methods agree | notes 14 | yes | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [3.k] | $K_A(y)=K_A(y\mid 1)$ | Complexity of a single object | 14 | yes | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [3.l] | $I_A(x{:}y)=K_A(y)-K_A(y\mid x)$ | Algorithmic information | 3, 14, 17 | yes ("complexity minus conditional complexity") | – | [Algorithmic information theory](https://en.wikipedia.org/wiki/Algorithmic_information_theory) |
| [3.m] | $I_A(x{:}y)\gtrsim 0$ | Information is "essentially positive" | 14 | yes | – | equation guide |
| [3.n] | $K_A(x\mid x)\approx0$, $I_A(x{:}x)\approx K_A(x)$ | Self-information check | notes 14 | formula only | – | equation guide |
| [3.o] | constant ≈ hundreds of bits | Size of the constant in practice | 14, notes 15 | yes | – | equation guide |

## §4 Conclusion (pp. 167–168)

| Eq. | Formula | Name | Slide | Name in notes | Homework | Definition |
|---|---|---|---|---|---|---|
| [4.a] | $K(x)=\min_t K^t(x)$ | Time-bounded complexity | 20 | yes ("complexity with a time limit") | – | [Kolmogorov complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) |
| [4.b] | $K(x)\approx\log_2 N$ | Randomness as incompressibility | notes 19, 20 | yes | – | [Algorithmically random sequence](https://en.wikipedia.org/wiki/Algorithmically_random_sequence) |

## Where the talk compares or combines equations

These are the places where two or more equations are used together. They carry the argument of the talk, so they matter most for both presenters.

| Slide | Equations | What the comparison shows |
|---|---|---|
| 3 | (6), (10), [3.l] | The same pattern three times: information = entropy − conditional entropy. The thesis of the paper |
| 5 (notes) | [1.a] + (1) | Card and coin: $32\times2=64$ outcomes, $5+1=6$ bits. Why the logarithm: counts multiply, bits add |
| 6 | [1.f] → [1.e] | 1.9 bits per character gives $N\approx2^{1.9\,n}$, so 84 bits for the sentence against 648 in UTF-8 |
| 6 (notes) | [1.f] vs. (8) vs. [3.f] | 1.9 (grammar) against our 2.47 (§2 model) and 2.49 (§3 compressor), and the guessers' 0.9–1.4 |
| 7 | [1.c] | Rounding up $\log_2 34$ and $\log_2 181$: 6 and 8 bits per character |
| 9 (notes) | (5), (6), (1) | The table as a subset of a Cartesian product; for unrelated variables the counts multiply and the bits add |
| 10 | (8) vs. [1.a] via (11) | The combinatorial entropy is the uniform special case of Shannon's |
| 10 (notes) | (9), (10), (13) | The Bayes link: prior $p(y)$, posterior $p(y\mid x)$; the symmetry of (13) |
| 12 | [2.b] vs. (6) | The combinatorial information is never negative, the individual probabilistic one can be |
| 14 | [3.m] vs. [2.b]; [3.l] vs. (6), (10) | The §2 paradox disappears; the pattern returns a third time |
| 15 (notes) | [1.f]/(8) vs. [3.f] | The guessing experiment read twice: as entropy (p. 159) and as conditional complexity (p. 167) |
| 17 | [3.l] ≈ compressor; [3.b] vs. lzma | $K$ replaced by a compressor; theory 25,219 bits against 3,552 found |
| 18 | [1.a], (8), [3.f] | Each description is a program given some background; $K(\text{novel})\le K(\text{model})+K(\text{novel}\mid\text{model})$ |
| 19 (notes) | [4.b] links [1.a] and [3.k] | "Take row $i$ of the list" is a program of about $\log_2 N$ bits: §3 contains §1 |
| 20 | [4.a], [4.b] | Complexity with a time limit; randomness defined by complexity |
| 21 | (6), (10), [3.l] | The three information formulas side by side |

## Summary

- 41 equations in the guide: 26 on a slide, 10 only in the speaker notes, 5 not in the talk: (2), (3), (4), [3.a], [3.d].
- Not named in the notes: the names **Hartley entropy**, **mutual information**, **invariance theorem** and **algorithmic information** never appear in the notes, although each equation is explained there in words (mutual information and invariance appear on the slides).
- Only as formulas: (7), (9), (12), [3.n].
- For the homework, (2) and (3) are the two related equations that are not in the talk: questions 2b·a and 2b·b compute exactly "frequency = count / total" and its entropy.
