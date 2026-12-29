# Tree suspensions and the failure of transfer for degree Turán densities

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 29 December 2026

[Paper](https://ghoulrabbit.github.io/tree-suspensions-degree-turan/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/tree-suspensions-degree-turan/) · [Version 1.0](https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.0)

We disprove Conjecture 4.1 of Ai, Ding, Liu and Yang. For every fixed number of roots at least two and every fixed tree depth, equal input densities can yield outputs separated by a positive constant. We determine the asymptotic supremum at each attainable input density.

## Tree suspensions of a single hypergraph

Does the degree Turán density of a tree suspension depend only on the degree Turán density of its input?

Ai, Ding, Liu and Yang proposed an exact two-part formula in Conjecture 4.1 on page 15. Their transfer functions establish this prediction for zero padding and in two depth-one regimes. Theorem 1.1 verifies the formula whenever the padding size t is smaller than the number of roots ℓ.

For fixed ℓ ≥ 2 and tree depth j ≥ 1, Theorem 1.3 gives two inputs of density zero with output densities separated by a positive constant in all sufficiently large uniformities. The obstruction persists if one changes the proposed formula.

Theorem 1.2 determines the asymptotic supremum at every attainable input density with a uniform relative error for the deficit from one. At depth one the limiting supremum for input density β is 1/(2 − β).

For two roots and depth one, the conjectured output at zero tends to exp(1 − √3), whereas the supremum tends to one half. Section 4.1 gives a finite counterexample. The construction forces a common mark across root copies even though a random completion rarely has repeated marks.

## 树悬挂后的最小度图兰密度与转移公式的失效

树悬挂的最小度图兰密度是否仅由输入密度决定？Ai、Ding、Liu 和 Yang 的猜想 4.1 给出了一个二部构造公式。定理 1.1 在填充点数小于根数时证实此公式。定理 1.3 证明，对任意固定根数 ℓ ≥ 2 和树深 j ≥ 1，一致性充分大时，两个密度同为零的输入能产生相差正常数的输出。定理 1.2 求出给定输入密度时输出上确界的渐近值，并给出一致误差。树深为 1 时，该上确界的极限为 1/(2 − β)。

## Problem and related results

- [Ai, Ding, Liu and Yang, Conjecture 4.1, p. 15](https://arxiv.org/pdf/2607.06518#page=15)
- [Tree suspensions, Definitions 2.1 and 2.3, p. 5](https://arxiv.org/pdf/2607.06518#page=5)
- [Lo and Markström, degree Turán density](https://arxiv.org/abs/1210.5726)
- [Xiao and Yang, prescribed number fields](https://arxiv.org/abs/2611.41011v2)
- [Xiao and Yang, denseness of single degree spectra](https://arxiv.org/abs/2612.20082)

## Verification

The proofs are in the paper. Version 1.0 has no computational supplement or Lean formalization.

## Citation

Zirun Nie. Tree suspensions and the failure of transfer for degree Turán densities. Preprint, version 1.0, 29 December 2026. https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.0

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)
