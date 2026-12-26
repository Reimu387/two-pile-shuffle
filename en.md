# Periods and fixed points of the two-pile shuffle

**A note on [OEIS A323712](https://oeis.org/A323712) and [A373416](https://oeis.org/A373416)**

Deal a deck of $n\ge 1$ cards from the top, alternately to the left and right, starting on the left. Each card goes on top of its pile. Place the left pile on the right. Let $a(n)$ be the least positive number of repetitions that restores the original deck. For five cards one deal gives $(5,3,1,4,2)$, and $a(5)=4$.

We prove three claims from David Lovler's entry. The period is at most the deck size. Moving from an even size to the next odd size either preserves the period or triples it. We give an exact test for this choice and classify all sizes of full period.

## 1. One orbit determines the period

Number positions from $1$ to $n$. Let $T(i)$ be the **old** position of the card now at position $i$. This is the inverse of the map tracking a card forward, so the two maps have the same order. Reading the odd positions in descending order followed by the even positions in descending order gives

$$
\begin{aligned}
T(i)&\equiv -2i \pmod{n+1} && (2\mid n),\\
T(i)&\equiv 2-2i \pmod n && (2\nmid n).
\end{aligned}
$$

For even $n$ label position $i$ by $i$ modulo $n+1$. For odd $n$ label it by $3i-2$ modulo $3n$. The latter choice works because multiplying the second congruence by $3$ gives

$$
3T(i)-2\equiv -2(3i-2)\pmod{3n}.
$$

In each case the labels are distinct, the top label is $1$, and $T$ multiplies labels by $-2$. Thus $T^k$ fixes the top position exactly when the multiplier $(-2)^k$ is $1$ modulo the chosen modulus. It then fixes every position. Writing $\operatorname{ord}_M(b)$ for the multiplicative order of $b$ modulo $M$, we obtain

$$
a(n)=
\begin{cases}
\operatorname{ord}_{n+1}(-2), & 2\mid n,\\
\operatorname{ord}_{3n}(-2), & 2\nmid n.
\end{cases}
$$

**First claim.** The orbit of the top position has length $a(n)$ and contains at most $n$ positions. Hence $a(n)\le n$. Equality means that this orbit contains every position.

## 2. When does the period triple?

Let $m=2s+1$ with $s\ge1$, write $m=3^r u$ with $3\nmid u$, and set $d=a(m-1)$. The exact rule is

$$
a(m)=
\begin{cases}
d, & 3^r\mid d,\\
3d, & 3^r\nmid d.
\end{cases}
$$

Write $v_3(b)$ for the exponent of $3$ in a nonzero integer $b$. For every positive integer $k$,

$$
v_3\bigl((-2)^k-1\bigr)=1+v_3(k).
$$

Indeed, if $3\nmid h$, then $(1-3)^h-1\equiv-3h\pmod9$. Each cubing raises the valuation by exactly one, since for $x=1+3t$ we have $x^2+x+1=3(1+3t+3t^2)$ and $x^3-1=(x-1)(x^2+x+1)$. Apply this to $k=3^j h$.

**Second claim.** Since $d=\operatorname{ord}_m(-2)$, the order modulo $3m$ is a multiple of $d$. We already have $m\mid(-2)^d-1$. Passing to $3m$ requires one more factor of $3$ in the modulus. The exponent $d$ works exactly when $1+v_3(d)\ge r+1$. Otherwise $1+v_3(d)=r$, so $2d$ still fails and $3d$ works. This proves the rule.

For example, both $15$ and $21$ are divisible by $3$ exactly once. Since $a(14)=4$, we get $a(15)=12$. Since $a(20)=6$, we get $a(21)=6$.

## 3. Which decks have full period?

**Even sizes.** Euler's theorem gives $a(n)\le\varphi(n+1)\le n$. Equality forces $p=n+1$ to be prime, since a composite modulus has a nonzero nonunit. For prime $p$, the order equals $p-1$ exactly when $-2$ is a primitive root modulo $p$. Primality alone does not suffice. For instance $a(10)=5$ although $11$ is prime.

**Odd sizes.** The labels $1,4,\ldots,3n-2$ run through all residues congruent to $1$ modulo $3$ in this range. Every label reached from $1$ is a unit modulo $3n$. If a prime $q\ne3$ divides $n$, either $q$ or $2q$ is congruent to $1$ modulo $3$. That label lies below $3n$ and is divisible by $q$, so it cannot be reached. Hence $a(n)<n$.

Conversely, for $n=3^r$ the valuation formula in Section 2 gives $3^{r+1}\mid(-2)^k-1$ exactly when $3^r\mid k$. Thus $a(3^r)=3^r$, including $r=0$.

**Third claim.** In set notation the classification is

$$
\{n\ge1:a(n)=n\}
=\{3^r:r\ge0\}
\cup\{p-1:p\text{ odd prime},\ \operatorname{ord}_p(-2)=p-1\}.
$$

The two sets are disjoint. The even part is [A163776](https://oeis.org/A163776), and their union in increasing order is [A373416](https://oeis.org/A373416).

## 4. Prior results and scope

- Doug Ensley, [*Unshuffling for the Imperfect Magician*](https://www.academia.edu/125121956/Unshuffling_for_the_Imperfect_Magician), *Math Horizons* (2004), Propositions 2–3, relates these deals to perfect shuffles and reversal.
- P. R. J. Asveld, [*Permuting operations on strings and their relation to prime numbers*](https://ris.utwente.nl/ws/portalfiles/portal/31934018/permuting.pdf#page=4), *Discrete Applied Mathematics* 159 (2011), Theorem 2.11, gives the even-size primitive-root criterion. His odd-size convention differs.
- C. A. Van Cott and K. Wang, [*Unshuffling a deck of cards*](https://arxiv.org/pdf/2302.03579#page=5), *Involve* 17 (2024), Proposition 2.2, gives the even-size order formula.
- The Lean contribution by @avivorly ([#38113](https://github.com/lefttosolve2/open-math-agents/pull/38113)), subsequently shortened by @jeanibarz ([#65287](https://github.com/lefttosolve2/open-math-agents/pull/65287)), proves both order formulas and the bound. Its [main statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a323712.lean) also covers prime sizes $p\ge5$. The adjacent-period test and full classification above are elementary deductions presented here. We make no priority claim.
