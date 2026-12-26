# 两叠洗牌的周期与固定点

**关于 [OEIS A323712](https://oeis.org/A323712) 与 [A373416](https://oeis.org/A373416) 的札记**

从牌顶开始，先左后右交替发完 $n\ge 1$ 张牌。每张新牌都盖在该叠的最上面，最后把左叠放到右叠上。记恢复原顺序所需的最少正次数为 $a(n)$。例如，五张牌洗一次得到 $(5,3,1,4,2)$，且 $a(5)=4$。

本文证明 David Lovler 条目中的三条猜想。洗牌周期至多等于牌数。从偶数张增至下一奇数张时，周期保持不变或变为三倍。我们给出区分两种情况的判据，并刻画所有周期恰好等于牌数的情形。

## 1. 一张牌的轨道决定整副牌的周期

将位置从 $1$ 到 $n$ 编号。令 $T(i)$ 为洗完后第 $i$ 张牌的**原位置**。它与跟踪牌的去向所得的置换互逆，因此阶相同。洗完后先读出降序的奇数位置，再读出降序的偶数位置，得到

$$
\begin{aligned}
T(i)&\equiv -2i \pmod{n+1} && (2\mid n),\\
T(i)&\equiv 2-2i \pmod n && (2\nmid n).
\end{aligned}
$$

偶数张时用模 $n+1$ 的 $i$ 标记位置。奇数张时用模 $3n$ 的 $3i-2$ 标记位置，理由是将第二个同余式乘以 $3$ 后可得

$$
3T(i)-2\equiv -2(3i-2)\pmod{3n}.
$$

两种标记都互不重复，顶部标记均为 $1$，而 $T$ 使标记乘以 $-2$。所以 $T^k$ 固定顶部位置当且仅当 $(-2)^k$ 在相应模数下为 $1$，此时所有位置都复原。以 $\operatorname{ord}_M(b)$ 表示 $b$ 模 $M$ 的乘法阶，得到

$$
a(n)=
\begin{cases}
\operatorname{ord}_{n+1}(-2), & 2\mid n,\\
\operatorname{ord}_{3n}(-2), & 2\nmid n.
\end{cases}
$$

**第一条。** 顶部位置的轨道长度等于 $a(n)$，最多包含 $n$ 个位置。因此 $a(n)\le n$。等号成立当且仅当这条轨道遍历所有位置。

## 2. 周期何时变为三倍？

令 $m=2s+1$，其中 $s\ge1$。写成 $m=3^r u$，其中 $3\nmid u$，并令 $d=a(m-1)$。精确判据为

$$
a(m)=
\begin{cases}
d, & 3^r\mid d,\\
3d, & 3^r\nmid d.
\end{cases}
$$

记 $v_3(b)$ 为非零整数 $b$ 中因子 $3$ 的指数。对任意正整数 $k$ 有

$$
v_3\bigl((-2)^k-1\bigr)=1+v_3(k).
$$

事实上，当 $3\nmid h$ 时，$(1-3)^h-1\equiv-3h\pmod9$。每次立方恰使指数增加一，因为对 $x=1+3t$ 有 $x^2+x+1=3(1+3t+3t^2)$，而 $x^3-1=(x-1)(x^2+x+1)$。写成 $k=3^j h$ 即得上式。

**第二条。** 因为 $d=\operatorname{ord}_m(-2)$，模 $3m$ 的阶一定是 $d$ 的倍数。已有 $m\mid(-2)^d-1$。将模数增为 $3m$，只需再检查一个因子 $3$。指数 $d$ 仍然可用当且仅当 $1+v_3(d)\ge r+1$。否则 $1+v_3(d)=r$，于是 $2d$ 仍不够，而 $3d$ 恰好可用。判据得证。

例如，$15$ 和 $21$ 都恰好含有一个因子 $3$。由 $a(14)=4$ 得 $a(15)=12$，而由 $a(20)=6$ 得 $a(21)=6$。

## 3. 哪些牌数具有满周期？

**偶数张。** 欧拉定理给出 $a(n)\le\varphi(n+1)\le n$。若等号成立，则 $p=n+1$ 必为素数，因为合数模数下必有非零的不可逆剩余类。当 $p$ 为素数时，阶为 $p-1$ 恰好等价于 $-2$ 是模 $p$ 的原根。仅有素性还不够，例如 $11$ 是素数，但 $a(10)=5$。

**奇数张。** 标记 $1,4,\ldots,3n-2$ 恰好取遍该范围内模 $3$ 余 $1$ 的数。从 $1$ 出发能到达的标记都与 $3n$ 互素。若有素数 $q\ne3$ 整除 $n$，则 $q$ 和 $2q$ 中恰有一个模 $3$ 余 $1$。这个标记小于 $3n$ 且被 $q$ 整除，故无法到达。因此 $a(n)<n$。

反过来，若 $n=3^r$，由第 2 节的指数公式，$3^{r+1}\mid(-2)^k-1$ 当且仅当 $3^r\mid k$。所以 $a(3^r)=3^r$，包括 $r=0$ 的情形。

**第三条。** 以集合表示，完整分类为

$$
\{n\ge1:a(n)=n\}
=\{3^r:r\ge0\}
\cup\{p-1:p\text{ odd prime},\ \operatorname{ord}_p(-2)=p-1\}.
$$

两个集合互不相交。偶数部分为 [A163776](https://oeis.org/A163776)，两集合取并后递增排列即为 [A373416](https://oeis.org/A373416)。

## 4. 已有结果与本文范围

- Doug Ensley 在 [*Unshuffling for the Imperfect Magician*](https://www.academia.edu/125121956/Unshuffling_for_the_Imperfect_Magician)（2004）命题 2、3 中研究了这种发牌操作与完美洗牌、反转之间的关系。
- P. R. J. Asveld 在 [*Permuting operations on strings and their relation to prime numbers*](https://ris.utwente.nl/ws/portalfiles/portal/31934018/permuting.pdf#page=4)（2011）定理 2.11 中给出偶数情形的原根判据。其奇数情形的约定与本文不同。
- C. A. Van Cott 与 K. Wang 在 [*Unshuffling a deck of cards*](https://arxiv.org/pdf/2302.03579#page=5)（2024）命题 2.2 中给出偶数情形的周期公式。
- @avivorly 在 [Lean 提交 #38113](https://github.com/lefttosolve2/open-math-agents/pull/38113) 中证明了奇偶两种周期公式和周期上界，@jeanibarz 随后在 [#65287](https://github.com/lefttosolve2/open-math-agents/pull/65287) 中简化了证明。其[主命题](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a323712.lean)还包括素数张牌 $p\ge5$ 的结论。本文给出相邻周期判据和固定点分类的初等推导，不主张首创。
