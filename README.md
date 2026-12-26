# Two-pile shuffle · 两叠洗牌的周期与固定点

[中文证明](zh.md) · [中文 PDF](zh.pdf) · [English proof](en.md) · [English PDF](en.pdf) · [Python verification](verify.py)

Why do 14 cards return after 4 shuffles, but 15 cards take 12? Why do 20 and 21 cards both take 6? This note gives an exact test and proves three claims from [OEIS A323712](https://oeis.org/A323712), including the classification of [A373416](https://oeis.org/A373416).

为什么 14 张牌洗 4 次复原，15 张牌却要洗 12 次，而 20 张和 21 张都只需洗 6 次？这份札记给出精确判据，并证明 [OEIS A323712](https://oeis.org/A323712) 中的三条猜想，包括固定点数列 [A373416](https://oeis.org/A373416) 的完整分类。

## One shuffle · 一次洗牌

Deal alternately from the top, left first. Place each new card on top of its pile, then put the left pile on the right. The leftmost card in each row is on top.

从牌顶开始，先左后右交替发牌，新牌盖在旧牌上，最后把左叠摞在右叠上。下图中每行最左边是牌顶。

~~~text
Start   初始    1  2  3  4  5
Left    左叠    5  3  1
Right   右叠    4  2
Result  合并    5  3  1  4  2
~~~

Let $a(n)$ be the first positive return time of all $n$ cards. The top card returns exactly when the whole deck does. 记 $a(n)$ 为整副牌首次复原的正次数。顶部那张牌第一次回到原位时，整副牌也恰好第一次复原。

## Three results · 三条结论

1. **Bound · 上界** — $a(n)\le n$ for every $n\ge1$.
2. **Adjacent sizes · 相邻牌数** — For odd $m\ge3$, let $d=a(m-1)$ and let $3^r$ be the largest power of three dividing $m$. The period stays at $d$ if $3^r\mid d$ and triples otherwise. 对奇数 $m\ge3$，令 $d=a(m-1)$，$3^r$ 为能整除 $m$ 的最大 $3$ 的幂。若 $3^r\mid d$，则 $a(m)=d$，否则 $a(m)=3d$。
3. **Full period · 满周期** — $a(n)=n$ precisely for powers of three (including 1) and sizes $p-1$ where $p$ is an odd prime with primitive root $-2$. 满周期牌数恰为 $3$ 的非负整数次幂，以及满足 $-2$ 是模奇素数 $p$ 的原根的 $p-1$。

In increasing order, [A373416](https://oeis.org/A373416) merges the powers of three with [A163776](https://oeis.org/A163776). 将下列两行合并并按升序排列，即得固定点数列。

| Family · 类别 | First terms · 前几项 |
|---|---|
| Odd · 奇数 | 1, 3, 9, 27, 81, 243, 729, … |
| Even · 偶数 | 4, 6, 12, 22, 28, 36, 46, 52, 60, 70, … |

## Verification · 计算核对

Run with Python 3.9 or later. No dependencies are required. 使用 Python 3.9 或以上版本，无需第三方库。

~~~bash
python verify.py
~~~

The script deals the cards directly, computes the least common multiple of the cycle lengths, then independently checks the order formula and all three conclusions. It checks 1,024 deck sizes and 511 adjacent pairs. Of these pairs, 114 show a tripling. The range contains 76 fixed points.

程序先模拟发牌，再求置换各循环长度的最小公倍数，独立核对周期公式与三条结论。前 1,024 种牌数中有 76 个固定点，511 组相邻偶数与奇数中有 114 组的周期变为三倍。

For an additional comparison, save the OEIS tables [b323712.txt](https://oeis.org/A323712/b323712.txt) and [b373416.txt](https://oeis.org/A373416/b373416.txt) beside the script. 下载上述两份数表至脚本所在目录后，可复核此次匹配的 1,024 个周期值和 60 个固定点。

~~~bash
python verify.py --periods b323712.txt --fixed b373416.txt
~~~

## Prior work · 已有成果

The [Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/758a2e6719948ff17652a0dfbb6a897f459471b1/proofs/oeis-a323712.lean#L163-L171) contains both order formulas. The [formal statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a323712.lean) covers the upper bound and a prime-size result. Sections 2 and 3 of this note give elementary deductions of the adjacent-size rule and the full classification. Section 4 credits the earlier shuffle literature. For odd sizes, the classification also follows from the [Hull–Dobell theorem](https://en.wikipedia.org/wiki/Linear_congruential_generator) applied to $x\mapsto -2x-1$ in zero-based coordinates, using the top-card orbit in Section 1.

已有 Lean 代码给出了两种周期公式，其主命题覆盖周期上界及素数张牌的结论。本文第 2、3 节推导相邻周期判据与完整分类，第 4 节列出相关文献。奇数情形也可结合第 1 节的顶部轨道性质，对从零编号的映射 $x\mapsto -2x-1$ 应用 Hull–Dobell 定理。

Prepared with OpenAI Codex. This expository note makes no claim of priority. 本文由 OpenAI Codex 协助整理，不主张首创。
