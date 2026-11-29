# Kolmogorov (1965) — *Three Approaches to the Quantitative Definition of Information*

**Synthetic summary** · A. N. Kolmogorov, *Problemy Peredachi Informatsii* 1(1), 1965, pp. 3–11. English translation reprinted in *International Journal of Computer Mathematics* 2 (1968), pp. 157–168. Page numbers refer to the 1968 reprint. Every equation is explained step by step in [the equation guide](equations.md).

---

## In one paragraph

Kolmogorov asks what it means to *measure* information. He reviews two existing answers: counting possibilities (**combinatorial**) and averaging over a probability distribution (**probabilistic**, i.e. Shannon). He then argues that both measure *sets* of possible messages, not individual objects. His third answer (**algorithmic**) is that the information in an object is the length of the shortest program that produces it. This makes "how much information is in *War and Peace*?" a meaningful question. The paper is one of the founding texts of what is now called **Kolmogorov complexity**.

## The argument at a glance

| | §1 Combinatorial | §2 Probabilistic | §3 Algorithmic |
|---|---|---|---|
| What is measured | a variable with $N$ possible values | a random variable with a distribution | one individual object |
| "Entropy" | $H(x)=\log_2 N$ | $H_W(x)=-\sum_x p(x)\log_2 p(x)$ | $K_A(y)$ = length of the shortest program for $y$ |
| Information of $x$ about $y$ | $I(x{:}y)=H(y)-H(y\mid x)$ | $I_W(x{:}y)=H_W(y)-H_W(y\mid x)$ | $I_A(x{:}y)=K_A(y)-K_A(y\mid x)$ |
| Needs probabilities? | no | yes | no |
| Weak spot | coarse: ignores frequencies | individual $I_W$ can be negative; what is the distribution of novels? | fixed only up to a constant; not computable; ignores run time |

The same pattern, *information = entropy − conditional entropy*, runs through all three columns. Kolmogorov builds §3 so that it mirrors §§1–2.

Notation (footnote, p. 157): $f \approx g$ means $f-g$ is bounded; $f \sim g$ means $f/g \to 1$.

## §1 The combinatorial approach (pp. 157–161)

- **Basic idea.** If $x$ can take $N$ values, its entropy is $H(x)=\log_2 N$. Fixing $x=a$ "removes" this entropy and communicates $I=\log_2 N$ bits. Entropies of independent variables add up (eq. 1). Example: there are $2^k(k+1)$ "words" made of $k$ zeros/ones plus one "2", so $I=k+\log_2(k+1)$.
- **Probability is not needed.** Kolmogorov stresses the approach's "logical independence of probabilistic assumptions" (p. 158). Even frequency-based coding can be done by counting. If the letter frequencies of a length-$n$ message have entropy $\chi \le h$, there are about $2^{nh}$ such messages, so about $nh$ bits suffice.
- **Language and poetry.** Ratner and Svetlova estimate $h = \log_2 N / n = 1.9 \pm 0.1$ bits per character for grammatically correct Russian (p. 159). Literary texts carry less, as "guessing continuations" experiments show. Rhymed iambic tetrameter needs a "residual entropy" of about 0.4. Genre style probably cuts the total from 1.9 to 1.1–1.2, which makes both translation and original poetry "remarkable". Measuring the information in "creative human endeavor" is "of the utmost significance" (p. 160).
- **Information between variables.** Let $Y_a$ be the set of values $y$ still possible when $x=a$. Then $H(y\mid a)=\log_2 N(Y_a)$ (eq. 5) and $I(x{:}y)=H(y)-H(y\mid x)$ (eq. 6). In the table on p. 160, $y$ has 4 values, so $H(y)=2$. $x=1$ leaves all 4 open (0 bits), $x=2$ leaves 2 (1 bit), and $x=3$ leaves 1 (2 bits). Also $H(x\mid x)=0$ and $I(x{:}x)=H(x)$ (eq. 7).

## §2 The probabilistic approach (pp. 161–162)

- **Shannon's theory.** Treating $x,y$ as random variables gives "a considerably richer system": eqs. 8–10 (above). $H_W \le H$, with equality for uniform distributions (eq. 11). The average $I_W(x,y)=M\,I_W(x{:}y)$ is symmetric in $x$ and $y$ (eq. 13); today it is called *mutual information*.
- **Paradox.** The combinatorial $I(x{:}y)$ is never negative, but the individual $I_W(x{:}y)$ can be. Only the *average* is "a true measure of the information content" (pp. 161–162).
- **Where it works.** It works for "bulk" information: many unrelated messages that obey statistical laws, such as a flow of congratulatory telegrams. There, mixing up probabilities and frequencies is harmless.
- **Where it breaks.** "What real meaning is there … in asking how much information is contained in 'War and Peace'?" Is the novel one of a set of "possible novels" with some probability distribution (p. 162)? The same problem affects the "hereditary information" of a roach. Either the distribution over "possible forms" has an unknown origin, or the traits are treated as weakly dependent random variables. Natural selection undermines the second option. Counting all forms that ever existed gives "a ridiculously low upper limit (something like < 100 bits)".

## §3 The algorithmic approach (pp. 163–167)

- **New target.** Kolmogorov now wants the information "conveyed by an *individual object x* about an *individual object y*" (p. 163). This only makes sense for large amounts. It is meaningless for `0110` vs `1100`. It makes sense for a table of $n$ random digits vs. the table of the last digits of their squares, which keeps about $(\log_2 10 - \tfrac{8}{10})\,n \approx 2.5n$ bits about the original. The 0.8 is the bit lost on 8 of the 10 digits, because pairs such as 2 and 8 both map to 4.
- **Definition.** A "programming method" is any partially recursive function $\varphi(p,x)=y$, in effect any algorithm. The relative complexity is the shortest program that turns $x$ into $y$:

$$K_\varphi(y\mid x)=\min_{\varphi(p,x)=y} l(p)\qquad(\infty \text{ if no such } p)$$

- **Fundamental theorem (invariance)** (p. 165). There is a universal method $A$ such that, for every method $\varphi$,

$$K_A(y\mid x)\le K_\varphi(y\mid x)+C_\varphi,$$

where $C_\varphi$ does not depend on $x$ or $y$. The idea: a universal function $\Phi(n,u)$ imitates any $\varphi$ given its index $n$, and the price is only the length of $n$. Two such optimal methods differ by at most a constant, $|K_{A_1}-K_{A_2}|\le C_{A_1A_2}$. Complexity is therefore machine-independent up to a constant.
- **Complexity and information** (p. 166):

$$K_A(y)=K_A(y\mid 1),\qquad I_A(x{:}y)=K_A(y)-K_A(y\mid x)$$

$I_A$ is "always essentially positive": it never falls below a fixed constant. This removes the paradox of §2. As in §§1–2, $K_A(x\mid x)\approx 0$ and $I_A(x{:}x)\approx K_A(x)$.
- **Price: no computability.** Partially recursive functions need not halt, and there is no general way to tell whether a program will produce a result. So $K$ "cannot be effectively calculated" (p. 165).
- **The constant matters little for big objects.** "Reasonable" choices should agree within "hundreds of bits instead of tens of thousands". The complexity of *War and Peace* is thus defined "with what amounts to uniqueness" (p. 167). Guessing experiments at Moscow State University gave upper estimates of 0.9–1.4 bits per character. N. G. Rychkov's 0.9–1.1 made "less successful guessers" suggest he had telepathic contact with the authors. Kolmogorov believes the approach yields, "in principle, a correct definition" of hereditary information.

## §4 Conclusion (pp. 167–168)

- **Limitation: time.** $K$ ignores the "difficulty" of running a program. Some objects have very short programs that need "a thoroughly unreal duration" to run. Kolmogorov plans to study $K^t(x)$, complexity under a time limit $t$, of which $K(x)$ is the unlimited case.
- **Outlook: randomness.** Suppose a large finite set $M$ of $N$ elements can be described by a short program. Then almost all of its members have $K(x)\approx\log_2 N$, and these are its "random" members. Randomness becomes *incompressibility*, a possible "new basis for probability theory" (details in his 1963 paper on tables of random numbers).

## Assessment

- **Reversal of direction.** Shannon and Weaver define information over an *ensemble*: information "relates not so much to what you do say, as to what you could say" (Weaver 1949, p. 8). Kolmogorov defines it for *what is actually there*. Probability is no longer assumed; it can be derived from complexity.
- **Strengths.** It is short and symmetrical, with one formula pattern across three theories. Its examples link mathematics to language, poetry and biology.
- **Weaknesses.** It is a sketch: proofs are mostly omitted ("it is easy to show"), and the constant is waved away. Because $K$ is uncomputable, every empirical number in the paper is only an upper bound.
- **Complexity ≠ meaning.** A random string has *maximal* complexity yet means nothing. Like Shannon's, Kolmogorov's measure is about description length, not semantics. This is the obvious discussion point for a cognitive-science audience.
- **Context (not in the text).** Solomonoff (1964) and Chaitin (1966) reached similar ideas independently. Kolmogorov cites neither.
- **Link to Floridi.** The combinatorial approach's independence from probability matches Floridi's diaphoric (difference-based) definition of data (Floridi 2010, *Information: A Very Short Introduction*, ch. 1).

> [!WARNING]
> **Source problems.** A plain-text version of the reprint used during preparation lacks pp. 157 and 166 and every displayed equation, so all formulas here were checked against the page images. The 1968 printing also has errors:
> - eq. 2 prints $p_r = s_r/s$; it should be $s_r/n$;
> - p. 158 says "requirement (2)", but means (3);
> - words are missing at the p. 161→162 page break ("$I(x{:}y)$ is always … content"; the sense is "non-negative");
> - p. 166 prints "$K_{A_1}(y\mid x) - K_{A_2}(y\mid x)$" where "$\approx$" is meant.
