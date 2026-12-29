# Version history

## 1.1 · 29 December 2026

* Theorem 1.1 now characterizes equality in the upper bound for every finite input with at least one edge. For $t\ge\ell$, intersections of the sets of bad first choices give an additional loss outside an almost largest $F$-free set. The argument includes $t=\ell$.
* Proposition 1.4 and Section 4.1 give explicit counterexamples to [Conjecture 4.1](https://arxiv.org/pdf/2607.06518#page=15) for every $s\ge1200$ at $\ell=2,j=1$, so every $k\ge1202$. A tree with 462 leaves forces all test classes while each internal test requires at most three child classes. The accompanying [verification](verify.py) checks the numerical estimates with rational arithmetic.
* The fixed-input strictness, the asymptotic supremum at fixed density and the separation from a single edge have distinct quantifiers. The source now makes these explicit and locates the interior crossing in the original notation.

## [1.0](https://github.com/GhoulRabbit/tree-suspensions-degree-turan/tree/v1.0) · 29 December 2026

The first version gave both bounds, equality for $t<\ell$, the uniform asymptotic supremum and a positive gap between inputs of density zero for each fixed $\ell\ge2,j\ge1$ in all sufficiently large uniformities. Its explicit pair-degree example at depth one used $s=30{,}000{,}000$.
