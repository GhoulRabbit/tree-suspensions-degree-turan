# Tree suspensions and the failure of transfer for degree Turán densities

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.1, 29 December 2026

[Paper](https://ghoulrabbit.github.io/tree-suspensions-degree-turan/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/tree-suspensions-degree-turan/) · [Version 1.1](https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.1) · [Version 1.0](https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.0)

Conjecture 4.1 of Ai, Ding, Liu and Yang fails. Two inputs of minimum ℓ-degree Turán density zero can have tree suspensions whose densities differ by a positive constant.

## Problem and results

Does the two-part lower bound of Ai, Ding, Liu and Yang always give the minimum ℓ-degree Turán density of a tree suspension? Write s = k−ℓ, let t be the number of private padding vertices on each branch and let j = s−t be the depth. The conjecture ranges over 1 ≤ ℓ &lt; k and 0 ≤ t &lt; s.

For each fixed ℓ ≥ 2 and j ≥ 1, and every sufficiently large s, there are two finite inputs of density zero whose outputs differ by a positive constant depending only on ℓ and j. One input is a single edge.

Let β be the input density and write G(r,b) for the probability that a binomial variable with parameters s and b is less than r. The proposed density is the maximum over 0 ≤ b ≤ 1 of the smaller of G(j,b) and G(j+ℓ,b)−(1−β)(1−b)^s. Replacing G(j+ℓ,b) by 1 gives our upper bound.

Theorem 1.1 gives an upper bound for every finite input F with at least one edge. Equality in this upper bound holds exactly when t &lt; ℓ. In that range the upper and conjectured lower bounds coincide. For t ≥ ℓ strictness at the upper bound leaves open the possibility of equality at the lower bound for particular inputs.

For fixed ℓ ≥ 2 and j ≥ 1, the difference between the upper bound and the supremum over inputs of attainable density β is at most C(ℓ,j)(1−β)/(log s)^(ℓ−1) for all sufficiently large s, uniformly in β. At depth one the upper bound is exactly 1/(2−β).

For ℓ = 2, j = 1 and every k ≥ 1202, Proposition 1.4 gives an input of density zero whose suspension density exceeds 0.4815. The conjectured value is below 0.48104.

## 树悬挂后的最小度图兰密度与转移公式的失效

Ai、Ding、Liu 和 Yang 的猜想 4.1 问树悬挂的两部构造是否总能达到最优。固定 ℓ ≥ 2 与深度 j ≥ 1，当 k 充分大时，两个最小 ℓ 度图兰密度都为零的输入，悬挂后密度可相差一个正常数。对每个有边有限输入，本文上界取等恰在 t &lt; ℓ 时，此时也达到猜想下界。在 ℓ = 2、j = 1 时，每个 k ≥ 1202 都有显式反例。

## Problem sources and related work

- [Ai, Ding, Liu and Yang, Conjecture 4.1, p. 15](https://arxiv.org/pdf/2607.06518#page=15)
- [Definition of the tree suspension, Definitions 2.1 and 2.3](https://arxiv.org/pdf/2607.06518#page=5)
- [Lower construction and known cases, Lemma 2.5 and Theorems 2.6, 2.9 and 2.10](https://arxiv.org/abs/2607.06518)
- [Xiao and Yang, prescribed number fields in single degree spectra](https://arxiv.org/abs/2611.41011v2)
- [Xiao and Yang, denseness in single degree spectra](https://arxiv.org/abs/2612.20082)

## Supplementary files

- [VERSION.md](VERSION.md)
- [verify.py](verify.py)

## Verification

The proofs are in the paper. Run python verify.py with Python 3.10 or later and assertions enabled to check the finite coefficient bounds and rational estimates in Section 4.1. The program verifies the arithmetic of the explicit counterexamples. The asymptotic argument is given in the text.

## Search terms

- Ai Ding Liu Yang Conjecture 4.1 tree suspension hypergraphs
- Does the degree Turán density of a tree suspension depend only on the input density?
- tree suspension transfer functions minimum degree hypergraph density
- 树悬挂后的最小度图兰密度只取决于原图的密度吗

## Citation

Zirun Nie. Tree suspensions and the failure of transfer for degree Turán densities. Preprint, version 1.1, 29 December 2026. https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.1

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)

```bibtex
@misc{Nie2026TreeSuspensionsDegreeTuran,
  author = {Nie, Zirun},
  title = {{Tree suspensions and the failure of transfer for degree Turán densities}},
  year = {2026},
  note = {Preprint, version 1.1},
  url = {https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.1}
}
```
