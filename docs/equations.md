# Kolmogorov (1965) — every equation, step by step

A companion to [the summary](summary.md) and [the presentation outline](talk/outline.md). Page numbers refer to the 1968 reprint. Every formula below was checked against the page images.

**How to read the labels.**

- Numbers in round brackets, (1)–(13), are Kolmogorov's own equation numbers.
- Formulas he did not number get a label in square brackets, such as [1.a] or [3.f]: section number plus a letter in reading order.
- Anything marked *not in the paper* is background added here to make a step clear.
- Every equation has a **Symbol by symbol** table and a **Read aloud** line. Notation that is new to you is explained in the next section.

---

## Notation and terminology

This section lists the notation of the paper with its standard mathematical names and a short example for each. The equation entries further down refer back to it.

### Variables, values and objects

A **variable** is a symbol that stands for an element of some set; a particular element is a **value** of the variable. Kolmogorov's $x$ and $y$ change their status from section to section:

- **§1:** $x$ is a variable that takes values in a finite set $X$.
- **§2:** $x$ is a **random variable**, a variable whose values occur with given probabilities.
- **§3:** $x$ and $y$ are **objects**, elements of a countable set of finite objects (texts, numbers, tables) that can be encoded as binary words.

Within one formula a symbol keeps one meaning, and upper- and lower-case letters are different symbols: $X$ is a set, $x$ is a variable with values in it.

| Symbol | Standard name | Meaning in this paper | Example |
|---|---|---|---|
| $x$, $y$ | variable (§1), random variable (§2), object (§3) | what the information is measured *of* or *about* | $x$ = outcome of a die roll |
| $a$ | a value of $x$ | one particular element of $X$ | $a=4$ |
| $X$, $Y$ | value set (set of possible values) | all values $x$ (resp. $y$) can take | $X=\{1,2,3,4,5,6\}$ |
| $N$ | cardinality | the number of elements of $X$, written $N=\lvert X\rvert$ | $N=6$ |
| $U$ | a subset of $X\times Y$ | the set of admissible pairs $(x,y)$ | see [1.g] |
| $Y_a$ | section of $U$ at $a$ | the values of $y$ compatible with $x=a$ | $Y_a=\{y\in Y:(a,y)\in U\}$ |
| $s$ | alphabet size | the number of distinct letters | 26 letters + space: $s=27$ |
| $n$ | message length (§1); index of a machine (§3 proof) | number of letters in a message | "banana": $n=6$ |
| $r$ | running index | numbers the letters, $r=1,\dots,s$ | $r=1$ for "a" |
| $s_r$ | absolute frequency | how often letter $r$ occurs in the message | "a" in "banana": $s_r=3$ |
| $p_r$ | relative frequency | $s_r/n$ | $3/6=0.5$ |
| $p(x)$ | probability (§2) | a number in $[0,1]$ | $p(\text{heads})=0.5$ |
| $p$ | program (§3) | a binary word fed to a programming method | `print("hi")` |
| $k$, $m$ | natural numbers | used in examples and for the number of segments | $k=10$ |
| $h$, $\chi$ | entropy per letter | an upper bound $h$; the frequency entropy $\chi$ of a message | $h=1.9$ |
| $H$, $I$, $K$ | entropy, information, complexity | the three central quantities | |
| $C$, $C_\varphi$ | constant | a number independent of the objects $x$, $y$ | |
| $t$ | time bound (§4) | permitted running time | |
| $M$ | expectation operator (§2); a finite set (§4) | | |
| $A$, $\varphi$, $\Phi$, $\Psi$ | functions (§3) | programming methods, i.e. partial recursive functions | |

The paper reuses three letters: $p$ (probability in §2, program in §3), $M$ (expectation in §2, a set in §4) and $n$ (length in §1, machine index in the §3 proof). The context always settles which is meant.

### Function notation

$f(x)$ denotes the value of the **function** $f$ at the **argument** $x$; it is read "f of x" and is not a product. A function of two arguments is written $f(p,x)$. A **partial function** may be undefined for some arguments.

| Written | Read | Meaning |
|---|---|---|
| $H(x)$ | "H of x" | the entropy of the variable $x$ |
| $p(x)$ | "p of x" | the probability of the value $x$ (the probability mass function) |
| $N(Y_a)$ | "N of Y-a" | Kolmogorov's notation for the cardinality $\lvert Y_a\rvert$ |
| $l(p)$ | "l of p" | the length of the binary word $p$; e.g. $l(0110)=4$ |
| $n(x)$ | "n of x" | the index (binary code) of the object $x$ (§3) |
| $\varphi(p,x)$ | "phi of p and x" | the output of method $\varphi$ on program $p$ and input $x$ (§3) |

### Subscripts, superscripts, primes

| Written | Read | Meaning |
|---|---|---|
| $x_1, x_2$ | "x one, x two" | **subscript as index**: distinct variables of the same kind |
| $p_r$ | "p sub r" | the relative frequency of letter number $r$ |
| $H_W$, $K_A$ | "H sub W", "K sub A" | **subscript as label**: $W$ marks the probabilistic version, $A$ the programming method used |
| $2^k$ | "2 to the power k" | **exponent**: $2^3=2\cdot2\cdot2=8$ |
| $K^t$ | "K superscript t" | a **label** for the time bound, not an exponent |
| $I'$ | "I prime" | a second quantity derived from $I$ |

### Sets

A **set** is a collection of distinct elements. It can be given by **enumeration**, listing its elements in curly braces:

$$X=\{x_1,x_2,\dots,x_N\},\qquad\text{e.g. } X=\{1,2,3,4,5,6\}$$

or by **set-builder notation**, stating a condition the elements must satisfy:

$$Y_a=\{\,y\in Y:(a,y)\in U\,\}$$

which reads "the set of all $y$ in $Y$ such that the pair $(a,y)$ belongs to $U$". Kolmogorov describes $X$, $Y$, $U$ and $Y_a$ in words, but these are the sets he means.

| Sign | Name | Meaning | Example |
|---|---|---|---|
| $\in$ | membership | "is an element of" | $3\in\{1,2,3\}$ |
| $\subseteq$, $\subset$ | inclusion | every element of the left set is in the right set (Kolmogorov writes $\subset$ for this) | $\{1,3\}\subseteq\{1,2,3\}$ |
| $\lvert X\rvert$ | cardinality | the number of elements | $\lvert\{1,3\}\rvert=2$ |
| $(a,y)$ | ordered pair | two elements in a fixed order; $(1,2)\ne(2,1)$ | $(2,3)$ |
| $X\times Y$ | Cartesian product | the set of all ordered pairs with first element in $X$ and second in $Y$ | $\{0,1\}\times\{a,b\}=\{(0,a),(0,b),(1,a),(1,b)\}$ |

The cardinality of a Cartesian product is the product of the cardinalities: $\lvert X\times Y\rvert=\lvert X\rvert\cdot\lvert Y\rvert$. This is the fact behind equation (1).

### Arithmetic and rounding

| Sign | Read | Meaning | Example |
|---|---|---|---|
| $2k$ or $2\cdot k$ | "two k" | multiplication (often the dot is left out) | $2\cdot5=10$ |
| $\dfrac{a}{b}$ or $a/b$ | "a over b" | division | $\dfrac{3}{6}=0.5$ |
| $\dots$ | "and so on" | all the terms in between, following the same pattern | $1+2+\dots+5=15$ |
| $\pm$ | "plus or minus" | error margin of an estimate | $1.9\pm0.1$: between 1.8 and 2.0 |
| $\lvert a\rvert$ | "absolute value of a" | the magnitude of a number, without its sign (on a set: cardinality) | $\lvert-3\rvert=3$ |
| $[I]$ | "integer part of I" | the **floor** $\lfloor I\rfloor$: the largest integer not exceeding $I$ | $[3.32]=3$ |
| $\lceil I\rceil$ | "ceiling of I" | the smallest integer not less than $I$ | $\lceil 3.32\rceil=4$ |
| $\infty$ | "infinity" | used as the value of $K$ when no program exists | |
| $n!$ | "n factorial" | $1\cdot2\cdot3\cdots n$ | $4!=24$ |

### The binary logarithm, $\log_2$

$\log_2 N$ is the exponent $e$ for which $2^e=N$: it answers **"2 to what power gives $N$?"** It is the inverse of the function $e\mapsto 2^e$.

| $N$ | 1 | 2 | 4 | 8 | 16 | 10 | 6 | $\tfrac12$ | $\tfrac14$ |
|---|---|---|---|---|---|---|---|---|---|
| $\log_2 N$ | 0 | 1 | 2 | 3 | 4 | ≈ 3.32 | ≈ 2.58 | −1 | −2 |

**Why it measures information.** To identify one element of an $N$-element set by yes/no questions, each answer can at best halve the remaining candidates. With $N=8$: $8\to4\to2\to1$, three questions, and $\log_2 8=3$. So $\log_2 N$ is the number of binary digits (**bits**) needed to single out one of $N$ alternatives.

Three properties are used throughout:

- **Product rule:** $\log_2(a\cdot b)=\log_2 a+\log_2 b$. Multiplying the number of alternatives adds their bits: $4\cdot8=32$ alternatives, $2+3=5$ bits.
- **$\log_2 1=0$:** one alternative carries no information.
- **Negative on $(0,1)$:** for $0<p<1$, $\log_2 p<0$; e.g. $\log_2\tfrac18=-3$. Probabilities lie in $[0,1]$, so entropy formulas carry a **minus sign** to make the result non-negative.

### Summation, $\Sigma$

$\sum_{r=1}^{s} f(r)$ is the **sum** of the terms $f(r)$ (the **summand**) as the **index of summation** $r$ runs from the **lower limit** 1 to the **upper limit** $s$. If only a variable is written underneath, as in $\sum_x$, the sum runs over all values of that variable.

| Written | Read | Means |
|---|---|---|
| $\sum_{r=1}^{3} r$ | "sum of r, for r from 1 to 3" | $1+2+3=6$ |
| $\sum_x p(x)$ | "sum of p of x over all x" | add $p(x)$ for every possible value $x$ (for probabilities this is always 1) |

Example, a fair coin with $p(\text{heads})=p(\text{tails})=\tfrac12$: $-\sum_x p(x)\log_2 p(x)=-\left(\tfrac12\cdot(-1)+\tfrac12\cdot(-1)\right)=1$ bit.

### Integral, $\int$ (only in [3.a])

The **integral** is the continuous analogue of the sum: it adds up contributions over a continuum of values instead of a discrete list. $\iint$ is a **double integral**, over two variables at once. In Kolmogorov's notation $P_{xy}(dx\,dy)$ is the probability that the pair $(x,y)$ falls into an infinitesimally small region $dx\,dy$. Following the paper does not require computing one.

### Relations

| Sign | Read | Meaning | Example |
|---|---|---|---|
| $=$ | "equals" | the same value, or "is defined as" | $H(x)=\log_2 N$ |
| $<$, $>$ | "less than", "greater than" | | $2<3$ |
| $\le$ | "at most" | less than or equal | $\chi\le h$: $\chi$ is never above $h$ |
| $\ge$ | "at least" | greater than or equal | |
| $\to$ | "tends to" | **limit**: approaches arbitrarily closely | $\tfrac{n+1}{n}\to1$ as $n\to\infty$ |
| $\approx$ | "equal up to a constant" | **Kolmogorov's definition:** $\lvert f-g\rvert\le C$ for a constant $C$, i.e. $f-g=O(1)$ | $n+5\approx n$; but $2n\not\approx n$, since the difference $n$ is unbounded |
| $\sim$ | "asymptotically equivalent" | the **ratio** tends to 1: $f/g\to1$ | $n+\sqrt n\sim n$: the ratio is 1.1 at $n=100$ and 1.01 at $n=10\,000$ |
| $\gtrsim$ | "at least, up to a constant" | $f\ge -C$ for a constant $C$ | $I_A(x{:}y)\gtrsim0$ in [3.m] |

> [!WARNING]
> In everyday maths $\approx$ means "roughly equal". In this paper it has the stricter meaning above. Note the difference between $\approx$ and $\sim$: $n+\sqrt n\sim n$ is true, but $n+\sqrt n\approx n$ is false, because the difference $\sqrt n$ keeps growing.

### Conditioning, $\mid$

$H(y\mid x)$ is read **"H of y given x"**: the **conditional** entropy of $y$, i.e. the uncertainty about $y$ when the value of $x$ is known. The same bar appears in the conditional probability $p(y\mid x)$ and the conditional complexity $K(y\mid x)$. What stands left of the bar is being measured; what stands right of it is assumed known.

Kolmogorov prints the bar as a slash: $H(y/x)$. **This slash is not division.** It means exactly the same as $H(y\mid x)$.

### Colon and comma in $I$

| Written | Read | Means |
|---|---|---|
| $I(x{:}y)$ | "information in x about y" | **one direction**: what learning $x$ tells us about $y$ |
| $I_W(x,y)$ | "information between x and y" | the **averaged, two-way** version (§2, (13)) |

### Probability

A **probability distribution** on a finite set $X$ assigns to each value $x$ a **probability** $p(x)\in[0,1]$ such that $\sum_x p(x)=1$. A **random variable** is a variable whose values follow such a distribution.

- **Joint probability** $p(x,y)$: the probability that $x$ and $y$ take these values together.
- **Conditional probability** $p(y\mid x)$: the probability of $y$ when $x$ is known (formula below).
- **Independence:** $x$ and $y$ are independent when $p(x,y)=p(x)\,p(y)$ for all values.
- **Relative frequency** (§1): the empirical counterpart of a probability, measured in one message, e.g. $p_r=s_r/n$. Kolmogorov's point in §1 is that frequencies can be used without assuming any probability distribution.

The conditional probability is defined as:

$$p(y\mid x)=\frac{p(x,y)}{p(x)}$$

### Expectation, $M$

$M$ is the **expectation operator** (Russian *matematicheskoe ozhidanie*, "mathematical expectation"; today written $\mathbb{E}$). It is the probability-weighted average:

$$M\,f(x)=\sum_x p(x)\,f(x)$$

Example: a payoff of 10 with probability 0.1 and 0 otherwise has expectation $0.1\cdot10+0.9\cdot0=1$.

### Minimum, $\min$

$\min S$ is the smallest element of a set of numbers $S$; e.g. $\min\{4,7,2\}=2$. A condition written under the sign restricts the candidates: $\min_{\varphi(p,x)=y} l(p)$ is "the minimum of $l(p)$ over all programs $p$ with $\varphi(p,x)=y$".

### Piecewise definition (cases)

A large left brace with several lines defines a quantity **piecewise**: each line gives a value together with the condition under which it applies.

### Big-O notation (only in a sketch)

$g(n)=O(f(n))$ means that $\lvert g(n)\rvert\le c\,f(n)$ for some constant $c$ and all large $n$. $O(1)$ therefore means "bounded", and $O(s\log n)$ in [1.e] marks a term that is negligible next to $n$ for large $n$.

### Greek letters

$\chi$ "chi", $\varphi$ "phi", $\Phi$ "capital phi", $\Psi$ "psi", $\varepsilon$ "epsilon", $\Sigma$ "capital sigma". They are symbols like any others.

### Computability terms (§3)

| Term | Meaning |
|---|---|
| **partial recursive** function | a function computable by an algorithm (e.g. a Turing machine) that may fail to halt, and hence be undefined, on some inputs; today "partial computable function" |
| **general recursive** function | a partial recursive function that is defined for every input (a total computable function) |
| **universal** function | a partial recursive $\Phi(n,u)$ that reproduces every partial recursive function $\varphi$ for a suitable index $n$; the idea of a universal Turing machine |
| **countable** set | a set whose elements can be listed as a sequence $x_1,x_2,x_3,\dots$ |
| **index** (numbering) | an injective encoding of objects as binary words, so that functions on objects can be treated as functions on words |
| **undecidability** | there is no algorithm that decides, for every program and input, whether the computation halts; this is why $K$ is not computable |

---

## 0 · The path through the paper

```mermaid
flowchart TD
    A["§1  H = log2 N<br/>count the options"] --> B["(1) additivity<br/>[1.c] whole bits"]
    B --> C["(2)(3) letter frequencies<br/>[1.e] log2 N ~ nh"]
    C --> D["(4) split into segments<br/>[1.f] Russian: h = 1.9"]
    A --> E["(5) H(y given a) = log2 N(Ya)<br/>(6) I = H(y) - H(y given x)<br/>(7) I(x:x) = H(x)"]
    E --> F["§2  (8)-(10) same pattern<br/>with probabilities"]
    F --> G["(11) H_W <= H<br/>(12) mirrors (7)"]
    G --> H["(13) averaged I_W is symmetric<br/>paradox: single I_W can be < 0"]
    H --> I["§3  [3.a] continuous I_W<br/>[3.b] squares example"]
    I --> J["[3.f] K(y given x) = shortest program<br/>[3.h] invariance theorem"]
    J --> K["[3.k] K(y) and [3.l] I_A = K(y) - K(y given x)<br/>[3.m] I_A >= -C resolves paradox"]
    K --> L["§4  [4.a] K with a time limit<br/>[4.b] random = K close to log2 N"]
    L -.->|back to the start| A
```

The whole paper repeats one recipe three times:

1. Define an **entropy**: something like "the number of bits needed to single out $y$".
2. Define a **conditional entropy**: "the number of bits still needed to single out $y$ once $x$ is known".
3. Define **information** as the difference: "how much knowing $x$ saved".

§1 does this by **counting**, §2 by **probability**, §3 by **programs**. §4 closes the loop: for a typical ("random") object, the algorithmic complexity of §3 comes back to the simple count $\log_2 N$ of §1.

| Step | §1 Combinatorial | §2 Probabilistic | §3 Algorithmic |
|---|---|---|---|
| Entropy | [1.a] $H(x)=\log_2 N$ | (8) $H_W(x)$ | [3.k] $K_A(y)$ |
| Conditional entropy | (5) $H(y\mid a)$ | (9) $H_W(y\mid x)$ | [3.f] $K_A(y\mid x)$ |
| Information | (6) $I(x{:}y)$ | (10) $I_W(x{:}y)$ | [3.l] $I_A(x{:}y)$ |
| Sanity check | (7) $I(x{:}x)=H(x)$ | (12) $I_W(x{:}x)=H_W(x)$ | [3.n] $I_A(x{:}x)\approx K_A(x)$ |
| Sign of information | always $\ge 0$ | single values can be $<0$; average (13) $\ge 0$ | $\ge -C$ [3.m] |

---

## §1 · The combinatorial approach (pp. 157–161)

### [1.a] Entropy of a variable — p. 157

$$H(x)=\log_2 N$$

**Read aloud:** "H of x equals log base 2 of N."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $x$ | a variable with values in a finite set $X$, e.g. the outcome of a die roll, $X=\{1,\dots,6\}$ |
| $H$ | entropy: the uncertainty about $x$, in bits |
| $H(x)$ | the entropy of $x$ (function notation) |
| $=$ | "is defined as" |
| $N$ | the cardinality of the value set, $N=\lvert X\rvert$ |
| $\log_2 N$ | the binary logarithm of $N$: the number of bits needed to single out one of the $N$ values |

**Example:** a die has $N=6$ faces, so $H=\log_2 6\approx 2.58$ bits: more than 2 but fewer than 3 yes/no questions on average.

**In plain words:** if a variable $x$ can take any of $N$ values, its "entropy" is $\log_2 N$ bits.

**Why a logarithm:** each yes/no question can halve the set of candidates, so $\log_2 N$ questions are enough to pin down one value out of $N$. For example, $N=8$ needs 3 questions.

**Leads to:** everything else. This is the only "entropy" §1 needs.

### [1.b] Information from fixing the value — p. 157

$$I=\log_2 N$$

**Read aloud:** "I equals log base 2 of N."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $I$ | "information": the amount of uncertainty that a message removes |
| $\log_2 N$ | the uncertainty there was before the message, i.e. $H(x)$ from [1.a] |

**Example:** being told "the die shows 4" gives you $\log_2 6\approx 2.58$ bits.

**In plain words:** saying "$x=a$" removes all the uncertainty, so it communicates exactly the entropy, $\log_2 N$ bits.

**Connection:** this is the simplest case of (6). Before the message $N$ options were open; after it, one. Information = entropy before − entropy after $=\log_2 N-\log_2 1$.

### (1) Independent variables add up — p. 157

$$H(x_1,x_2,\dots,x_k)=H(x_1)+H(x_2)+\dots+H(x_k)$$

**Read aloud:** "the entropy of x-one, x-two, up to x-k together equals the entropy of x-one plus the entropy of x-two plus … plus the entropy of x-k."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $x_1,x_2,\dots,x_k$ | $k$ variables, distinguished by the subscript index |
| $\dots$ | ellipsis: the terms in between |
| $H(x_1,\dots,x_k)$ | the **joint** entropy of the $k$ variables taken together |
| $H(x_1)+\dots+H(x_k)$ | the sum of the individual entropies |
| $N_1,\dots,N_k$ (in the text) | the cardinalities of the value sets $X_1,\dots,X_k$ |
| *independently* (in the text) | every combination of values is possible, so the joint value set is the Cartesian product $X_1\times\dots\times X_k$ |

**Example:** a coin ($N_1=2$, 1 bit) and a die ($N_2=6$, ≈ 2.58 bits). Together there are $2\cdot6=12$ combinations, and $\log_2 12\approx3.58=1+2.58$ bits.

**In plain words:** if $x_1,\dots,x_k$ take values *independently* in sets with $N_1,\dots,N_k$ elements, the joint entropy is the sum of the individual entropies.

**Derivation:** independence means every combination is possible, so the joint variable has $N_1 N_2\cdots N_k$ values. Then:

$$\log_2(N_1N_2\cdots N_k)=\log_2 N_1+\log_2 N_2+\dots+\log_2 N_k$$

**Why it matters:** this additivity is the reason for using a logarithm at all. It is also the property that §2 keeps for independent random variables, and that §3 keeps up to a constant.

### [1.c] Whole binary digits — p. 158

$$I'=\begin{cases} I & \text{for integral } I\\ [I]+1 & \text{for fractional } I\end{cases}$$

**Read aloud:** "I-prime equals I if I is a whole number, and the integer part of I plus one if it is not."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $I$ | the information, which can be a fraction like 3.32 |
| $I'$ | "I-prime": the number of actual 0/1 digits needed, which must be whole |
| big brace | piecewise definition |
| integral $I$ | $I$ is an integer, like 3 |
| fractional $I$ | $I$ is not an integer, like 3.32 |
| $[I]$ | the integer part (floor): $[3.32]=3$ |
| $[I]+1$ | the next whole number up: 4 |

**In plain words:** to transmit $I$ bits of information you need $I'$ actual binary digits. Here $[I]$ is the integer part, so $I'$ is $I$ rounded *up*, today written $\lceil I\rceil$.

**Example:** $N=10$ gives $I=\log_2 10\approx 3.32$, so 4 binary digits are needed, because 3 digits only give 8 codes.

### [1.d] Worked example: $k$ binary digits plus one "2" — p. 158

The number of "words" made of $k$ zeros and ones plus a single "2":

$$2^k(k+1)$$

Their information content:

$$I=k+\log_2(k+1)$$

The number of binary digits needed (footnote notation $\approx$, so "up to a bounded error"):

$$I'\approx k+\log_2 k$$

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $k$ | how many 0/1 symbols the word contains |
| $2^k$ | $2\cdot2\cdots2$ ($k$ times): the number of different 0/1 patterns of length $k$ |
| $k+1$ | the number of places where the single "2" can stand |
| $2^k(k+1)$ | $2^k$ times $(k+1)$: every pattern combined with every place |
| $\log_2(k+1)$ | the bits needed to say *where* the "2" is |
| $\approx$ | Kolmogorov's "equal up to a bounded difference" (toolkit) |

**Small example, $k=2$:** there are $2^2\cdot3=12$ words. Here they all are: 002, 012, 020, 021, 102, 112, 120, 121, 200, 201, 210, 211. So $I=\log_2 12\approx3.58=2+\log_2 3$: 2 bits for the 0/1 pattern plus ≈ 1.58 bits for the position of the "2".

**Step by step:**

1. The word has $k+1$ positions. The "2" can stand in any of them: $k+1$ choices.
2. The other $k$ positions are each 0 or 1: $2^k$ choices.
3. Multiply: $2^k(k+1)$ words. Take $\log_2$, which by the reasoning of (1) turns the product into a sum: $k$ bits for the binary part plus $\log_2(k+1)$ bits for the position of the "2".
4. Rounding up ([1.c]) adds less than 1 bit, and $\log_2(k+1)-\log_2 k\to 0$. So the difference between $I'$ and $k+\log_2 k$ stays bounded, which is what $\approx$ means.

**Example:** $k=10$ gives $11\,264$ words, $I\approx 13.46$ bits, so 14 binary digits are needed. $k+\log_2 k\approx 13.32$.

### (2) Letter frequencies — p. 158

$$p_r=\frac{s_r}{n}$$

**Read aloud:** "p-r equals s-r divided by n."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $s$ | how many different letters the alphabet has (e.g. 27: 26 letters + space) |
| $r$ | which letter we are talking about: $r=1$ for the first letter, $r=2$ for the second, … up to $r=s$ |
| $s_r$ | the absolute frequency of letter $r$ (number of occurrences); the subscript makes it a different symbol from $s$ |
| $n$ | the total length of the message |
| $p_r$ | the **relative frequency** of letter $r$ |

**Example:** in "banana" ($n=6$), "a" appears 3 times, "n" 2 times and "b" once. The relative frequencies are $3/6=0.5$, $2/6\approx0.33$ and $1/6\approx0.17$. They add up to 1.

**In plain words:** a message of length $n$ is written in an alphabet of $s$ letters. Letter number $r$ occurs $s_r$ times, so its relative frequency is $p_r$.

> [!WARNING]
> The 1968 print shows $p_r=s_r/s$. That cannot be right, because $s$ is the size of the alphabet. The frequencies only sum to 1 if the denominator is the message length $n$.

**Important:** these are *observed frequencies in one message*, not probabilities of a random source. Kolmogorov wants to show how far one gets without probability theory.

### (3) An upper bound on the frequency entropy — p. 158

$$\chi=-\sum_{r=1}^{s}p_r\log_2 p_r\le h$$

**Read aloud:** "chi equals minus the sum, for r from 1 to s, of p-r times log base 2 of p-r; and chi is at most h."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $\chi$ | the *frequency entropy* of the message, in bits per letter |
| $\sum_{r=1}^{s}$ | sum over the letters, index $r$ running from 1 to $s$ |
| $p_r$ | the relative frequency of letter $r$, from (2) |
| $\log_2 p_r$ | a negative number; $-\log_2 p_r$ is the **surprise** of letter $r$ in bits (rare letters surprise more) |
| $p_r\log_2 p_r$ | the surprise of letter $r$, weighted by how often it occurs |
| $-$ in front | makes the result non-negative, since each $\log_2 p_r\le0$ |
| $\le h$ | "is at most $h$": $h$ is a given upper limit, in bits per letter |

**Example:** for "banana":

$$\chi=-\left(0.5\log_2 0.5+\tfrac13\log_2\tfrac13+\tfrac16\log_2\tfrac16\right)\approx 0.5+0.53+0.43=1.46\text{ bits per letter}$$

Using only the relative frequencies, each letter of "banana" costs about 1.46 bits on average.

**In plain words:** we only know that the letter frequencies of the message have "entropy" $\chi$ of at most $h$.

**Connection:** the formula looks exactly like Shannon's entropy (8), but here it is just a function of the counted frequencies from (2). This is the bridge between §1 and §2.

### [1.e] How many such messages exist — p. 158

$$H=\log_2 N\sim nh$$

**Read aloud:** "H equals log base 2 of N, which grows like n times h."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $N$ | here: the number of messages of length $n$ whose relative letter frequencies satisfy (3) |
| $\log_2 N$ | the bits needed to say which one of these messages was sent |
| $\sim$ | "grows like": the ratio of the two sides gets closer to 1 as $n$ gets larger |
| $nh$ | $n$ times $h$: message length times bits per letter |

**Example:** with $n=1000$ letters and $h=2$ bits per letter, about $2000$ bits are needed. There are roughly $2^{2000}$ such messages.

**In plain words:** let $N$ be the number of messages of length $n$ that satisfy (3). For large $n$, $\log_2 N$ grows like $nh$. So about $nh$ binary digits are enough to transmit any one of them, by plain counting and indexing.

> [!WARNING]
> The print says "messages satisfying requirement (2)". The constraint meant is (3).

**Why it is true** (*sketch, not in the paper*):

1. Fix the exact letter counts $s_1,\dots,s_s$. The number of messages with these counts is the multinomial coefficient $n!/(s_1!\cdots s_s!)$, i.e. the number of ways to rearrange the letters. For "banana" that is $6!/(3!\cdot2!\cdot1!)=60$. Stirling's formula, a standard approximation for factorials, shows that its logarithm is $n\chi+O(s\log n)$.
2. There are at most $(n+1)^s$ possible count vectors, which is only polynomially many in $n$.
3. So $\log_2 N$ is $n$ times the largest achievable $\chi\le h$, plus terms of order $\log n$. When $h\le\log_2 s$ that largest value is essentially $h$, hence $\log_2 N\sim nh$.

**The point:** Shannon's entropy formula appears here *without any probabilistic assumption*, purely from counting sequences. Kolmogorov stresses this "logical independence of probabilistic assumptions" (p. 158).

### (4) Splitting the message into segments — p. 159

$$\chi\ge\frac{1}{n}\left[n_1\chi_1+n_2\chi_2+\dots+n_m\chi_m\right]$$

**Read aloud:** "chi is at least one over n times the sum of n-one chi-one, n-two chi-two, up to n-m chi-m."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $\chi$ | the frequency entropy (3) of the **whole** message, in bits per letter |
| $m$ | the number of segments $S_1,\dots,S_m$ the message $S$ is split into |
| $n_1,\dots,n_m$ | the lengths of the segments, with $n_1+\dots+n_m=n$ |
| $\chi_1,\dots,\chi_m$ | the frequency entropy (3) of each segment separately |
| $n_i\chi_i$ | length times bits per letter = bits needed to code segment $i$ with its own frequencies |
| $\tfrac1n[\dots]$ | the total divided by $n$: a length-weighted average, in bits per letter |
| $\ge$ | "is at least" |

**Example:** "aaaabbbb" ($n=8$). For the whole message the relative frequencies are ½ and ½, so $\chi=1$ bit per letter, 8 bits in total. Split it into the segments "aaaa" and "bbbb": each uses one letter only, so $\chi_1=\chi_2=0$. The right-hand side is $\tfrac18[4\cdot0+4\cdot0]=0\le1$. Coding the segments separately is far cheaper; only the letter used in each segment has to be specified.

**In plain words:** cut the message $S$ into $m$ segments $S_1,\dots,S_m$ of lengths $n_1,\dots,n_m$, where $n_1+\dots+n_m=n$. Let $\chi_i$ be the frequency entropy of segment $i$. Then the entropy of the whole message is at least the length-weighted average of the segment entropies.

**Why it is true:** the frequencies of the whole message are the length-weighted average of the segment frequencies. Entropy is a *concave* function: the entropy of an average is at least the average of the entropies.

**Why it matters:** a coder can encode segment by segment, using each segment's own frequencies. That costs about $n_1\chi_1+\dots+n_m\chi_m$ bits, plus a small overhead for each segment's counts. By (4) this is at most $n\chi\le nh$. So, as Kolmogorov says, "it is not essential to begin by determining the frequencies $p_r$ for the entire message". This is the idea behind **adaptive** (one-pass) compression.

### [1.f] The entropy of Russian — p. 159

$$h=\frac{\log_2 N}{n}=1.9\pm0.1$$

**Read aloud:** "h equals log base 2 of N, divided by n, which is 1.9 plus or minus 0.1."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $N$ | the number of grammatically correct Russian texts of length $n$ |
| $n$ | the length of the text in characters, spaces included |
| $\log_2 N$ | the bits needed to pick out one of those texts |
| $\dfrac{\log_2 N}{n}$ | divided by the length: bits **per character** |
| $\pm0.1$ | the estimate is uncertain: somewhere between 1.8 and 2.0 |

**Interpretation:** $2^{1.9}\approx3.7$. It is as if, at each character, grammar left you about 3.7 equally good choices.

**In plain words:** Ratner and Svetlova estimated this value. $N$ is the number of Russian texts of length $n$ (counted in "symbols including spaces") that use words from Ozhegov's dictionary and are grammatically correct. The quantity is [1.e] read backwards: bits per character of grammatical freedom.

**Related numbers** (not formulas, pp. 159–160):

| Quantity | Value (bits per character) |
|---|---|
| Grammatical Russian, combinatorial | 1.9 ± 0.1 |
| After the stylistic limits of a genre | "no more than 1.1–1.2" |
| "Residual entropy" needed by rhymed iambic tetrameter | about 0.4 |

**Reading:** after grammar and genre there is still freedom (≈ 1.1–1.2) above what strict verse consumes (≈ 0.4). So poetry, and its translation, is possible but "remarkable".

### [1.g] The set of still-possible values — p. 160

$$(a,y)\in U$$

**Read aloud:** "the pair a, y is in U."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $X$, $Y$ | the sets of all values of $x$ and of $y$ |
| $X\times Y$ | Cartesian product: all ordered pairs, admissible or not |
| $U$ | the subset $U\subseteq X\times Y$ of **admissible** pairs |
| $(a,y)$ | ordered pair: $x$ takes the value $a$, $y$ the value $y$ |
| $\in$ | membership: "is an element of" |
| $Y_a$ | all $y$ that can occur together with $x=a$; in set notation $Y_a=\{y:(a,y)\in U\}$, read "the set of $y$ such that the pair $(a,y)$ is in $U$" |

**Example** from the table in (6): the pairs $(2,1)$ and $(2,3)$ are possible, $(2,2)$ and $(2,4)$ are not. So $Y_2=\{1,3\}$.

**In plain words:** $x$ and $y$ are *related* when not every pair in $X\times Y$ is possible. $U$ is the set of possible pairs. For a given $a\in X$, the set $Y_a$ contains all $y$ with $(a,y)\in U$, i.e. the values of $y$ still possible once we know $x=a$.

### (5) Conditional entropy — p. 160

$$H(y\mid a)=\log_2 N(Y_a)$$

**Read aloud:** "H of y given a equals log base 2 of the cardinality of Y-a."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $y$ | the variable whose remaining uncertainty is measured |
| $\mid$ | "given": what is on the right is already known (Kolmogorov prints a slash, $H(y/a)$, which is **not** division) |
| $a$ | the value of $x$ we have just learnt |
| $H(y\mid a)$ | the uncertainty about $y$ that is left once we know $x=a$ |
| $N(Y_a)$ | the cardinality $\lvert Y_a\rvert$: the number of values of $y$ compatible with $x=a$ |

**Example:** if $x=2$, then $Y_2=\{1,3\}$, so $N(Y_2)=2$ and $H(y\mid 2)=\log_2 2=1$ bit: one yes/no question is left.

**In plain words:** once $x=a$ is known, the remaining entropy of $y$ is the log of the number of $y$ values still possible.

**Connection:** this is [1.a] applied to the smaller set $Y_a$.

### (6) Information of $x$ about $y$ — p. 160

$$I(x{:}y)=H(y)-H(y\mid x)$$

**Read aloud:** "I of x about y equals H of y minus H of y given x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $I(x{:}y)$ | the information that $x$ gives **about** $y$; the colon means "about", and the order matters |
| $H(y)$ | the uncertainty about $y$ **before** we learn anything |
| $H(y\mid x)$ | the uncertainty about $y$ **after** we learn $x$, from (5) |
| $-$ | subtract: before minus after = how much uncertainty disappeared |

**In plain words:** the information that $x$ conveys about $y$ is the entropy of $y$ minus the entropy left after learning $x$.

**Kolmogorov's table** (p. 160). "+" marks a possible pair:

| $x \backslash y$ | 1 | 2 | 3 | 4 | $N(Y_x)$ | $H(y\mid x)$ | $I(x{:}y)$ |
|---|---|---|---|---|---|---|---|
| 1 | + | + | + | + | 4 | 2 | **0** |
| 2 | + | − | + | − | 2 | 1 | **1** |
| 3 | − | + | − | − | 1 | 0 | **2** |

Here $H(y)=\log_2 4=2$. Learning $x=1$ rules nothing out, $x=2$ halves the options, and $x=3$ pins $y$ down.

**Notice:**

- $H(y\mid x)$ and $I(x{:}y)$ are *functions of the value* of $x$. There is no averaging yet; $y$ is a "bound variable".
- Since $Y_x\subseteq Y$, we always have $N(Y_x)\le N(Y)$, so $I(x{:}y)\ge 0$. This is the property that §2 loses.

### (7) A variable tells everything about itself — p. 161

$$H(x\mid x)=0,\qquad I(x{:}x)=H(x)$$

**Read aloud:** "H of x given x equals zero, and I of x about x equals H of x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $H(x\mid x)$ | the uncertainty about $x$ once we already know $x$: there is none, so 0 |
| $I(x{:}x)$ | the information that $x$ gives about itself |
| the comma and wide space | two separate statements written on one line |

**Why the second follows from the first:** put $y=x$ into (6): $I(x{:}x)=H(x)-H(x\mid x)=H(x)-0=H(x)$.

**In plain words:** knowing $x$ leaves no uncertainty about $x$, so $x$ carries all of its own entropy as information about itself. This is a sanity check that each approach has to pass; see (12) and [3.n].

Before §2, Kolmogorov briefly mentions the "**ε-entropy**" of sets in metric spaces: the information needed to designate an object up to a given accuracy. That is the combinatorial route to continuous quantities.

---

## §2 · The probabilistic approach (pp. 161–162)

Now $x$ and $y$ are random variables with a joint distribution. Each formula of §1 gets a probabilistic twin, marked with the index $W$.

### (8) Shannon entropy — p. 161

$$H_W(x)=-\sum_x p(x)\log_2 p(x)$$

**Read aloud:** "H-W of x equals minus the sum, over all values x, of p of x times log base 2 of p of x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $H_W$ | the probabilistic version of entropy; the label $W$ just marks "with probabilities" |
| $p(x)$ | the probability of the value $x$, with $0\le p(x)\le1$ |
| $\log_2 p(x)$ | negative, because $p(x)\le1$ |
| $-\log_2 p(x)$ | the **surprise** of seeing $x$, in bits: $p=1\Rightarrow0$, $p=\tfrac12\Rightarrow1$, $p=\tfrac14\Rightarrow2$, $p=\tfrac18\Rightarrow3$ |
| $p(x)\cdot(\dots)$ | weights each surprise by its probability |
| $\sum_x$ | sum over all values of $x$ |

So (8) is the **expected surprise**, $M[-\log_2 p(x)]$.

**Example:** a coin that lands heads 90 % of the time. Heads surprises you by $-\log_2 0.9\approx0.15$ bits, tails by $-\log_2 0.1\approx3.32$ bits. On average:

$$H_W=0.9\cdot0.15+0.1\cdot3.32\approx0.47\text{ bits}$$

This is less than the 1 bit of a fair coin, because the biased coin is easier to predict.

**In plain words:** the average number of bits needed to identify $x$ when values occur with probabilities $p(x)$.

**Connection to §1:** if all $N$ values are equally likely, $p(x)=1/N$ and (8) reduces to $\log_2 N$, i.e. [1.a]. Formally it is (3) with probabilities in place of frequencies.

### (9) Conditional entropy for one value of $x$ — p. 161

$$H_W(y\mid x)=-\sum_y p(y\mid x)\log_2 p(y\mid x)$$

**Read aloud:** "H-W of y given x equals minus the sum, over all values y, of p of y given x times log base 2 of p of y given x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $p(y\mid x)$ | the conditional probability of $y$ given $x$, $p(x,y)/p(x)$ |
| $\sum_y$ | sum over the values of $y$, with $x$ held fixed |
| $H_W(y\mid x)$ | the conditional entropy of $y$ for this particular value of $x$ |

**Example** (from [2.b] below): when $x=b$, $y$ is 0 or 1 with 50 % each, so $H_W(y\mid b)=-\left(\tfrac12\log_2\tfrac12+\tfrac12\log_2\tfrac12\right)=1$ bit.

**In plain words:** the uncertainty about $y$ that is left *for this particular value* of $x$.

**Connection:** this is the twin of (5). Like (5), it is still a function of the value of $x$. In modern notation it is $H(Y\mid X=x)$, not the averaged $H(Y\mid X)$.

The print has a small typo, "$H_W(y/x =$", with the closing bracket missing.

### (10) Information, probabilistic version — p. 161

$$I_W(x{:}y)=H_W(y)-H_W(y\mid x)$$

**Read aloud:** "I-W of x about y equals H-W of y minus H-W of y given x."

**Symbol by symbol:** exactly as in (6), but each $H$ is now the probabilistic $H_W$ from (8) and (9).

**In plain words:** the same recipe as (6). It is again a function of the observed value of $x$; today it is sometimes called the "specific information" of that value.

### (11) Probabilistic ≤ combinatorial — p. 161

$$H_W(x)\le H(x),\qquad H_W(y\mid x)\le H(y\mid x)$$

**Read aloud:** "H-W of x is at most H of x, and H-W of y given x is at most H of y given x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $H_W$ | entropy computed **with** the probabilities, (8) and (9) |
| $H$ | entropy computed by **counting** options, [1.a] and (5) |
| $\le$ | "is at most" |

**Example:** the biased coin above has $H_W\approx0.47$ bits, while counting gives $H=\log_2 2=1$ bit, and $0.47\le1$.

**In plain words:** a distribution can only *reduce* the entropy compared with plain counting. Equality holds when the distributions on $X$ and on $Y_x$ are uniform.

**Why:** among all distributions on $N$ values, the uniform one has the largest entropy, $\log_2 N$. Unequal probabilities make some values predictable, which lowers the average surprise.

**But:** Kolmogorov notes that $I_W(x{:}y)$ and $I(x{:}y)$ are "not related by an inequality of a particular direction". Both terms of the difference move, so the difference can go either way.

### (12) The sanity check again — p. 161

$$H_W(x\mid x)=0,\qquad I_W(x{:}x)=H_W(x)$$

**Read aloud:** "H-W of x given x equals zero, and I-W of x about x equals H-W of x." The symbols are as in (7), with the probabilistic versions.

**Connection:** the exact twin of (7).

### [2.a] Averages — p. 161

$$M\,H_W(y\mid x),\qquad M\,I_W(x{:}y)$$

**Read aloud:** "the average of H-W of y given x, and the average of I-W of x about y."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $M$ | expectation over $x$: $M\,f(x)=\sum_x p(x)\,f(x)$ |
| $H_W(y\mid x)$ | from (9): one number for each value of $x$ |
| $M\,H_W(y\mid x)$ | those numbers averaged into a single number |

**Example** (from [2.b] below): $x=a$ has probability 0.9 and leaves 0 bits; $x=b$ has probability 0.1 and leaves 1 bit. The average is $0.9\cdot0+0.1\cdot1=0.1$ bits.

**In plain words:** the new thing that probability gives us is the ability to *average over $x$*. $M\,H_W(y\mid x)$ is the modern conditional entropy $H(Y\mid X)$.

### (13) Mutual information — p. 161

$$I_W(x,y)=M\,I_W(x{:}y)=M\,I_W(y{:}x)$$

**Read aloud:** "I-W of x and y equals the average of I-W of x about y, which equals the average of I-W of y about x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $I_W(x,y)$ | with a **comma**: the averaged, two-way information between $x$ and $y$ |
| $M\,I_W(x{:}y)$ | the average, over $x$, of what $x$ tells about $y$ |
| $M\,I_W(y{:}x)$ | the average, over $y$, of what $y$ tells about $x$ |
| $=\dots=$ | all three are the same number |

**In plain words:** the *average* information is the same in both directions: $x$ tells us as much about $y$ on average as $y$ tells us about $x$. Kolmogorov says it "symmetrically characterizes the 'closeness of the relation' between $x$ and $y$". Today it is called **mutual information**, $I(X;Y)$.

**Why it is symmetric** (*standard derivation, not in the paper*):

$$M\,I_W(x{:}y)=H_W(y)-M\,H_W(y\mid x)=H_W(x)+H_W(y)-H_W(x,y)$$

Here $H_W(x,y)$ is the entropy of the **pair**: how uncertain we are about $x$ and $y$ together. The right-hand side does not change when $x$ and $y$ are swapped.

### [2.b] The paradox: one value can carry *negative* information — pp. 161–162

In §1, $I(x{:}y)\ge 0$ always. In §2 a single $I_W(x{:}y)$ can be negative, and only the average (13) is "a true measure of the information content". The paper states this without an example. Here is a small one (*not in the paper*):

| $x$ | $P(x)$ | $y$ given $x$ | $H_W(y\mid x)$ |
|---|---|---|---|
| $a$ | 0.9 | always 0 | 0 |
| $b$ | 0.1 | 0 or 1, each 50 % | 1 |

Overall, $P(y=0)=0.9\cdot1+0.1\cdot0.5=0.95$, so $H_W(y)=-(0.95\log_2 0.95+0.05\log_2 0.05)\approx 0.286$ bits. Then:

$$I_W(a{:}y)\approx 0.286-0=0.286,\qquad I_W(b{:}y)\approx 0.286-1=-0.714$$

Learning $x=b$ makes $y$ *more* uncertain than before (50/50 instead of 95/5), so its information is negative. The average is still non-negative:

$$M\,I_W(x{:}y)=0.9\cdot0.286+0.1\cdot(-0.714)\approx 0.186\text{ bits}$$

The combinatorial version of the same situation has $Y_a=\{0\}$ and $Y_b=\{0,1\}$. That gives $I(a{:}y)=1$ and $I(b{:}y)=0$, both non-negative. §3 is designed to get back this property for individual objects.

> [!IMPORTANT]
> **Why §2 is not enough for Kolmogorov** (p. 162). The formulas need a probability distribution. That is fine for "bulk" information such as a stream of telegrams. But what is the distribution over "possible novels" that would give the information in *War and Peace*? §3 removes the distribution.

---

## §3 · The algorithmic approach (pp. 163–167)

### [3.a] Mutual information for continuous variables — p. 163

$$I_W(x,y)=\iint P_{xy}(dx\,dy)\,\log_2\frac{P_{xy}(dx\,dy)}{P_x(dx)\,P_y(dy)}$$

**Read aloud:** "I-W of x and y equals the double integral of P-x-y of d-x d-y times log base 2 of P-x-y of d-x d-y over P-x of d-x times P-y of d-y."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $\iint$ | double integral over the values of $x$ and $y$ |
| $dx$, $dy$ | infinitesimal ranges of $x$ and of $y$ |
| $P_{xy}(dx\,dy)$ | the **joint** probability that $x$ and $y$ fall into these ranges |
| $P_x(dx)$, $P_y(dy)$ | the **marginal** probabilities of $x$ alone and of $y$ alone |
| the fraction | how much more (or less) often the two values occur together than they would if $x$ and $y$ were independent. Under independence the ratio is 1 and $\log_2 1=0$: no information |
| $\log_2(\dots)$ | that ratio expressed in bits |

This is (13) again, with sums replaced by integrals. You do not need to compute it; the point is that the result is a finite number.

**In plain words:** (13) written for continuous variables. The entropy of a continuous variable is infinite: infinitely many digits are needed to pin down a real number. But the *information between* two variables is often finite.

**Why Kolmogorov shows it:** it supports his claim that the fruitful notion is information "conveyed by an object $x$ about an object $y$", not the entropy of one object on its own. His example: a map tells us a lot about a region, but the microstructure of the paper and ink has nothing to do with the microstructure of the terrain.

### [3.b] Example: last digits of squares — pp. 163–164

The rule: replace each digit by the last digit of its square.

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| last digit of square | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

The new table holds this much information about the original table of $n$ random digits:

$$\left(\log_2 10-\frac{8}{10}\right)n\approx 2.52\,n\text{ bits}$$

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $n$ | how many digits the table has |
| $\log_2 10\approx3.32$ | the bits in one random digit (10 equally likely options) |
| $\tfrac{8}{10}=0.8$ | the bits lost per digit by squaring (explained below) |
| $(\dots)\,n$ | per-digit amount times the number of digits |
| $x^2$ (below) | "x squared" $=x\cdot x$; e.g. $7^2=49$, last digit 9 |

**Step by step**, using the §2 formulas for one digit $x$ (uniform over 0–9) and $y=$ last digit of $x^2$:

1. The outputs 0 and 5 come from one digit each, with probability $1/10$. The outputs 1, 4, 6 and 9 come from two digits each, with probability $2/10$.
2. $H_W(y)=2\cdot\tfrac{1}{10}\log_2 10+4\cdot\tfrac{2}{10}\log_2 5$. Since $\log_2 5=\log_2 10-1$, this equals $\log_2 10-0.8\approx 2.52$.
3. $y$ is a function of $x$, so $H_W(y\mid x)=0$, and the information equals $H_W(y)$.
4. The digits are independent, so by additivity, as in (1), $n$ digits give $n$ times as much.

**Intuition:** on 8 of the 10 digits the rule cannot tell two inputs apart (2 and 8, 3 and 7, 4 and 6, 1 and 9), so 1 bit is lost for each of them. That is $0.8$ bits per digit on average.

**Why it is in §3:** the table is *one specific object*, yet the number is meaningful because $n$ is large. Compare the 4-digit words `0110` and `1100`, where asking about information is "meaningless". Individual information only makes sense when the amount is large.

### [3.c] The definition holds only up to a constant — p. 164

$$I_{A_1}\approx I_{A_2},\quad\text{i.e.}\quad \lvert I_{A_1}-I_{A_2}\rvert\le C_{A_1A_2}$$

**Read aloud:** "I-A-one is equivalent to I-A-two, that is, the size of their difference is at most C-A-one-A-two."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $A_1$, $A_2$ | two universal programming methods (compare: two programming languages) |
| $I_{A_1}$ | the information measured with method $A_1$ |
| $\lvert\dots\rvert$ | the size of the difference, whichever of the two is larger |
| $C_{A_1A_2}$ | a fixed number that depends only on the two methods, not on the objects |

**Analogy:** a Python program can be run in Java by adding a Python interpreter written in Java. That interpreter is written once and has a fixed length; this fixed length plays the role of $C$.

**In plain words:** the algorithmic information $I_A(x{:}y)$ will depend on a choice $A$ of "universal programming method". Two reasonable choices $A_1$ and $A_2$ give values that differ by at most a constant, which depends on the two methods but not on $x$ or $y$. This is announced here and proved in [3.h]–[3.j].

### [3.d] Objects and their binary names — p. 164

The objects form a countable set:

$$X=\{x\}$$

**Symbol by symbol** for the three formulas of this entry:

| Symbol | Stands for |
|---|---|
| $X=\{x\}$ | the countable set of all objects $x$ under consideration (texts, numbers, tables, …) |
| $n(x)$ | the index of $x$: a binary word beginning with 1 that encodes $x$ |
| $l(x)$ | the length of $n(x)$ in bits |
| $D$ | the set of all binary words beginning with 1 |
| $D\subset X$ | binary words are themselves objects |
| $C$ | a constant |
| $(x,y)$ | the ordered pair, itself an element of $X$ |
| $l(x,y)$ | the length of the index of the pair |
| $C_x$ | a constant that depends on $x$ only, **not** on $y$ |

**Example:** the word "cat" in 8-bit ASCII is encoded by a 24-bit word (3 bytes).

Each object $x$ gets an **index** $n(x)$: a finite binary word that starts with a 1. Its length is $l(x)$. Kolmogorov makes three assumptions.

**Assumption 1: one name per object.** The map from $X$ to the set $D$ of such binary words is one-to-one.

**Assumption 2: binary words are objects too.** $D\subset X$, the index function on $D$ is computable ("generally recursive"), and for $x\in D$:

$$l(n(x))\le l(x)+C$$

Intent: treating a binary word as an object costs at most a constant number of extra bits in its name. This lets *programs*, which are binary words, also be *inputs*.

**Assumption 3: pairs are objects, and pairing is cheap.** The ordered pair $(x,y)$ is in $X$, its index is computable from the indices of $x$ and $y$, and:

$$l(x,y)\le C_x+l(y)$$

Here $C_x$ depends only on $x$. Fixing the first element of a pair costs only a constant. This is exactly what the proof of the fundamental theorem uses: [3.i], $l(n,p)\le l(p)+C_n$.

Kolmogorov adds that the results do not change under any other computable indexing with the same properties, in the sense of $\approx$.

### [3.e] A programming method — p. 165

$$\varphi(p,x)=y$$

**Read aloud:** "phi of p and x equals y."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $\varphi$ | a programming method: a partial recursive function of two arguments (compare: an interpreter for a programming language) |
| $p$ | a **program**, written as a binary word |
| $x$ | the **input** given to the program |
| $y$ | the **output** |

**Example:** $\varphi$ = "run Python", $p$ = a Python source file, $x$ = an input file, $y$ = what the program prints.

**In plain words:** a "programming method" is any function that takes a **program** $p$ and an **input object** $x$ and returns an object $y$. "In accordance with the views now universally accepted in modern mathematical logic", $\varphi$ must be **partially recursive**: computable by some algorithm that may fail to stop on some inputs.

### [3.f] Relative complexity — p. 165

$$K_\varphi(y\mid x)=\begin{cases}\displaystyle\min_{\varphi(p,x)=y} l(p)\\[4pt] \infty \quad\text{if there is no } p \text{ such that } \varphi(p,x)=y\end{cases}$$

**Read aloud:** "K-phi of y given x equals the smallest length of p, among all programs p for which phi of p and x equals y; or infinity if there is no such p."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $K_\varphi(y\mid x)$ | the complexity of $y$ given $x$, measured with method $\varphi$ |
| $\min_{\varphi(p,x)=y}$ | "the smallest value, among all programs $p$ that turn $x$ into $y$" |
| $l(p)$ | the length of program $p$ in bits |
| $\infty$ | "no program can do it": infinitely complex |
| big brace | the first line if such a program exists, the second line otherwise |

**Example:** $y$ = "01" written 1000 times (2000 characters). The program `print("01"*1000)` has only 16 characters, so the complexity of $y$ is at most that. A string of 2000 random characters has no such shortcut.

**In plain words:** the complexity of $y$ given $x$ is the length of the **shortest program** that turns $x$ into $y$ using method $\varphi$.

**Connection:** this is the algorithmic twin of the conditional entropies (5) and (9). It counts bits still needed to specify $y$ once $x$ is available, but for *individual* objects and without any distribution.

The print shows "$K({}_\varphi y/x)$"; read $K_\varphi(y\mid x)$.

### [3.g] Computable functions on objects — p. 165

$$v=\varphi(u),\qquad n(v)=\Psi[n(u)]$$

**Read aloud:** "v equals phi of u, and the name of v equals psi of the name of u."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $u$, $v$ | an input object and the output object |
| $\varphi$ | a function from objects to objects |
| $n(u)$, $n(v)$ | their binary names (indices) |
| $\Psi$ | the corresponding function on indices (binary words) |
| $[\ ]$ | ordinary brackets, the same as $(\ )$ |

**In plain words:** recursion theory is about numbers or binary words, not about abstract objects. So a function $\varphi$ from $X$ to $X$ is called partially recursive if the corresponding map $\Psi$ on the binary *names* is partially recursive.

**Consequence** (p. 165): partially recursive functions need not be defined everywhere, and there is no general method to decide whether a program will ever produce a result. Therefore $K_\varphi(y\mid x)$ **cannot be effectively calculated**, even when it is known to be finite.

### [3.h] Fundamental theorem (invariance) — p. 165

$$K_A(y\mid x)\le K_\varphi(y\mid x)+C_\varphi$$

**Read aloud:** "K-A of y given x is at most K-phi of y given x plus C-phi."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $A$ | one special, **universal** programming method |
| $K_A(y\mid x)$ | the complexity of $y$ given $x$, measured with $A$ |
| $\varphi$ | any partial recursive programming method |
| $K_\varphi(y\mid x)$ | the complexity measured with that other method |
| $C_\varphi$ | a fixed extra cost that depends only on $\varphi$, **not** on $x$ or $y$ |
| $\le\dots+$ | "is at most … plus" |

**Analogy:** whatever language $\varphi$ is, $A$ can run its programs after a fixed-length "translator" is put in front. So $A$ is never worse than $\varphi$ by more than the length of that translator.

**In plain words:** there exists one partially recursive $A(p,x)$ that is at least as good as *every* other method $\varphi$, up to a constant $C_\varphi$. The constant depends on $\varphi$ but **not on $x$ or $y$**.

**Why it matters:** without this theorem, "complexity" would depend on the arbitrary choice of programming language. With it, the choice only shifts values by a bounded amount.

### [3.i] The proof — pp. 165–166

**Symbol by symbol** for the formulas of the proof:

| Symbol | Stands for |
|---|---|
| $\Phi$ | a **universal** partial recursive function: given the index of $\varphi$, it reproduces $\varphi$ |
| $n$ | **here** the index of the simulated function $\varphi$. This is *not* the message length $n$ of §1; the paper reuses the letter |
| $u$ | the argument passed to the simulated function |
| $q$, $p$ | programs for the simulated function |
| $(n,q)$ | ordered pair (index, program), which serves as a program for $A$ |
| $l(n,p)$ | the length of the index of that pair |
| $C_n$ | the constant overhead for prefixing the index $n$ (assumption 3 of [3.d]) |

**Step 1, a universal function.** There is a partially recursive $\Phi(n,u)$ that can imitate any other partially recursive function, once the right index $n$ is fixed:

$$\varphi(u)=\Phi(n,u)$$

This is the "universal Turing machine" idea: $n$ is the description of the machine to simulate.

**Step 2, define $A$.** A program for $A$ is a pair $(n,q)$: "which machine" plus "which program for that machine".

$$A((n,q),x)=\Phi(n,(q,x))$$

Footnote (p. 166): $\Phi(n,u)$ is defined only when $n\in D$, and $A(p,x)$ only when $p$ has the form $(n,q)$ with $n\in D$.

**Step 3, compare.** Let $p$ be the shortest $\varphi$-program for $y$ given $x$, so $l(p)=K_\varphi(y\mid x)$. Let $n$ be the index of $\varphi$. Then:

$$y=\varphi(p,x)=\Phi(n,(p,x))$$

so

$$A((n,p),x)=y,\qquad l(n,p)\le l(p)+C_n$$

The first part says that $(n,p)$ is an $A$-program for $y$. The second is assumption 3 of [3.d]: prefixing the fixed name $n$ costs only a constant. Since $K_A$ is the *shortest* $A$-program, $K_A(y\mid x)\le l(n,p)\le K_\varphi(y\mid x)+C_n$. This is [3.h] with $C_\varphi=C_n$.

### [3.j] Any two optimal methods agree up to a constant — p. 166

$$\lvert K_{A_1}(y\mid x)-K_{A_2}(y\mid x)\rvert\le C_{A_1A_2}$$

**Read aloud:** "the size of the difference between K-A-one and K-A-two of y given x is at most C-A-one-A-two." The symbols are as in [3.c], with complexity $K$ in place of information $I$.

**In plain words:** Kolmogorov calls methods that satisfy the theorem **asymptotically optimal**. For two of them, $A_1$ and $A_2$, apply [3.h] in both directions, with $A_2$ as the "other method" for $A_1$ and vice versa:

$$K_{A_1}\le K_{A_2}+C,\qquad K_{A_2}\le K_{A_1}+C'$$

Together these give the bound, i.e. $K_{A_1}\approx K_{A_2}$. Complexity is **machine-independent up to a constant**. This also proves [3.c] for information.

The print ends this line with "i.e., $K_{A_1}(y/x)-K_{A_2}(y/x)$", where "$\approx$" is meant.

### [3.k] Complexity of a single object — p. 166

$$K_A(y)=K_A(y\mid 1)$$

**Read aloud:** "K-A of y equals K-A of y given 1."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $K_A(y)$ | the complexity of $y$ on its own: the shortest program that prints $y$ with no help |
| $1$ | a fixed, trivial object used as an uninformative input |
| $K_A(y\mid1)$ | the conditional complexity of $y$ given this trivial input, from [3.f] |

**In plain words:** the (unconditional) complexity of $y$ is its complexity given a trivial input, the object "1", which carries no information about $y$.

**Connection:** this is the algorithmic twin of the entropies [1.a] and (8).

### [3.l] Algorithmic information — p. 166

$$I_A(x{:}y)=K_A(y)-K_A(y\mid x)$$

**Read aloud:** "I-A of x about y equals K-A of y minus K-A of y given x."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $K_A(y)$ | the shortest program for $y$ **without** help |
| $K_A(y\mid x)$ | the shortest program for $y$ **when $x$ is provided** as input |
| $-$ | the difference: bits saved by having $x$ |
| $I_A(x{:}y)$ | the information in object $x$ about object $y$ |

**Example:** let $y$ be a long text and $x$ the same text encrypted by shifting every letter one place in the alphabet. Given $x$, the short program "shift every letter back" produces $y$, so $K_A(y\mid x)$ is tiny and $I_A(x{:}y)$ is almost all of $K_A(y)$. If $x$ is an unrelated text, it saves nothing and $I_A(x{:}y)\approx0$.

**In plain words:** the information that object $x$ conveys about object $y$ is how many bits shorter the description of $y$ becomes when $x$ is available.

**Connection:** the third use of the recipe, after (6) and (10).

### [3.m] Information is "essentially positive" — p. 166

$$I_A(x{:}y)\gtrsim 0$$

**Read aloud:** "I-A of x about y is at least zero, up to a constant."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $\gtrsim$ | "at least, up to a fixed amount": $I_A(x{:}y)\ge -C$ for some fixed $C$ |
| $C$ | a fixed number that depends only on the method $A$ |
| $A(p,1)$ (in the proof) | the method that runs $p$ on the trivial input 1, i.e. ignores $x$ |

**In plain words:** $I_A(x{:}y)$ is never less than some negative constant $-C$ that depends only on the chosen method $A$. Since the theory is meant for large amounts of information, $\lvert C\rvert$ is negligible.

**Proof** (footnote, p. 166): use the "comparison method" $\varphi(p,x)=A(p,1)$, which simply ignores its input $x$. By [3.h]:

$$K_A(y\mid x)\le K_\varphi(y\mid x)+C_\varphi=K_A(y)+C_\varphi$$

So $I_A(x{:}y)=K_A(y)-K_A(y\mid x)\ge -C_\varphi$. In words: having $x$ can never make $y$ much harder to describe, because a program can always ignore $x$.

**Connection:** this removes the paradox of [2.b]. Individual information is meaningful again, as in §1.

### [3.n] The sanity check, a third time — p. 166

$$K_A(x\mid x)\approx 0,\qquad I_A(x{:}x)\approx K_A(x)$$

**Read aloud:** "K-A of x given x is equivalent to zero, and I-A of x about x is equivalent to K-A of x." The symbols are as in [3.f] and [3.l]; $\approx$ is Kolmogorov's "equal up to a bounded difference".

**In plain words:** a constant-length program "copy the input" produces $x$ from $x$. So $x$ carries (almost) all of its own complexity as information about itself. This is the twin of (7) and (12), now holding up to a constant.

### [3.o] How big is the constant in practice? — p. 167

The constant is not a formula, but Kolmogorov gives figures:

| Claim | Value |
|---|---|
| Spread between "reasonable" universal methods | "hundreds of bits instead of tens of thousands" |
| Hence the complexity of *War and Peace* | defined "with what amounts to uniqueness" |
| Upper estimates of conditional complexity of literary text from guessing experiments (Moscow State University) | 0.9–1.4 bits per character |
| N. G. Rychkov's estimates | 0.9–1.1 bits per character |

Guessing gives only **upper** estimates. A good guesser is in effect a short "program" (with the language, style and content knowledge as the condition $x$) for the next letters. Because $K$ is not computable ([3.g]), upper bounds are all one can get.

> [!TIP]
> **Not in the paper, but the natural next step.** In §2, (13) shows that averaged information is symmetric. For $I_A$ Kolmogorov proves only positivity, not symmetry. Symmetry *does* hold, $I_A(x{:}y)\approx I_A(y{:}x)$, but only up to a logarithmic term, not a constant. This "symmetry of algorithmic information" was proved shortly afterwards by Kolmogorov and Levin.

---

## §4 · Conclusion (pp. 167–168)

### [4.a] Complexity with a time limit — p. 167

$$K^t(x),\qquad K(x)=\min_t K^t(x)$$

**Read aloud:** "K-t of x; and K of x equals the smallest K-t of x over all time limits t."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $t$ | the allowed running time ("difficulty"), e.g. a number of computation steps |
| $K^t(x)$ | the shortest program that outputs $x$ **within** time $t$; the raised $t$ is a label, not a power |
| $\min_t$ | the minimum over all time bounds; equivalently, no time bound at all |
| $K(x)$ | the complexity from §3, without any time limit |

**In plain words:** $K^t(x)$ is the length of the shortest program that produces $x$ within a "difficulty" (running time) $t$. Allowing more time can only make shorter programs eligible, so $K^t(x)$ does not increase with $t$. The §3 complexity is the case without a limit: "the minimum of $K^t(x)$ on the removal of constraints on $t$".

**Why it matters:** some objects have a very short program that needs "a thoroughly unreal duration" to run. $K$ alone calls such objects simple; $K^t$ would not. (The print says "constraints on $r$"; read $t$.)

### [4.b] Randomness — p. 168

If a finite set $M$ with $N$ elements can be described by a program much shorter than $\log_2 N$, then almost all $x\in M$ satisfy:

$$K(x)\approx\log_2 N$$

**Read aloud:** "K of x is equivalent to log base 2 of N."

**Symbol by symbol:**

| Symbol | Stands for |
|---|---|
| $M$ | **here** a finite set of objects (not "average" as in §2), e.g. all strings of 1000 bits |
| $N$ | the cardinality $\lvert M\rvert$ |
| $x\in M$ | $x$ is one member of $M$ |
| $K(x)$ | the complexity of $x$ |
| $\approx\log_2 N$ | equal, up to a constant, to the bits needed to specify $x$ by its position in an enumeration of $M$ |

**Example:** $M$ = all strings of 1000 bits. Then $N=2^{1000}$ and $\log_2 N=1000$. Almost every such string needs about 1000 bits to describe: it cannot be compressed. A string like "0101…01" is a rare exception, because it has a short program.

Kolmogorov calls these elements the **"random"** elements of $M$. This is the seed of the definition *random = incompressible*, and of a possible "new basis for probability theory".

**Why it is true** (*standard counting argument, not in the paper*):

1. **Upper bound.** Any $x\in M$ can be described by "the description of $M$" plus "the position of $x$ in $M$". That takes about $\log_2 N$ bits plus a short extra part.
2. **Lower bound for most $x$.** There are fewer than $2^{k}$ binary programs shorter than $k$ bits, because $1+2+4+\dots+2^{k-1}=2^k-1$. So fewer than $N/2^{c}$ elements can have $K(x)<\log_2 N-c$, i.e. at most a fraction $2^{-c}$ of $M$. With $c=10$, at least 99.9 % of the members are within 10 bits of $\log_2 N$.

**Closing the loop:** the §1 count $\log_2 N$ from [1.a] reappears as the complexity of a *typical individual* member of the set. The combinatorial measure turns out to be the algorithmic measure for random objects.

---

## Printed errors in the 1968 reprint (equations only)

| Where | Printed | Should be |
|---|---|---|
| (2), p. 158 | $p_r=s_r/s$ | $p_r=s_r/n$ |
| [1.e], p. 158 | "requirement (2)" | requirement (3) |
| (9), p. 161 | $H_W(y/x =$ | $H_W(y/x) =$ |
| [3.f], p. 165 | $K({}_\varphi y/x)$ | $K_\varphi(y/x)$ |
| [3.j], p. 166 | "i.e., $K_{A_1}(y/x)-K_{A_2}(y/x)$" | $K_{A_1}(y/x)\approx K_{A_2}(y/x)$ |
| [4.a], p. 167 | "constraints on $r$" | constraints on $t$ |

The words missing at the p. 161 → 162 page break ("$I(x{:}y)$ is always [non-negative]") affect the text around [2.b], not a formula.
