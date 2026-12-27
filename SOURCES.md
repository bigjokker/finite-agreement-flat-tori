# Sources and scope

## Three distinct questions

The frequency lattice of a flat torus determines its positive Laplace eigenvalues on functions by multiplying squared lengths by $4\pi^2$. The covolume of the frequency lattice is the reciprocal of the torus volume. These conventions matter when comparing cutoff statements.

1. **Recovery at a given height.** For a target whose Gram entries on and above the diagonal are independent over the rationals, we determine the least universal factor multiplying the last successive minimum squared. The rival need not satisfy any initial independence condition. This statement concerns the entire list through a height, with all copies at the endpoint.
2. **Length of agreement.** A bound on the number of initial observations also requires control of how widely the first and last successive minima differ. The growth result on [page 13](paper.pdf#page=13) imposes that control explicitly.
3. **Number of completions.** For a finite list ending at a given position, a last tie can be incomplete. We allow every real positive Gram matrix of the stated dimension. Isolation is taken up to change of integral basis. The two explicit input lists have only finitely many answers. Their full spectra are all different.

## Related work

- [Wolpert (1978)](https://doi.org/10.1090/S0002-9947-1978-0514879-9) and [Nilsson, Rowlett and Rydell (2023)](https://doi.org/10.1090/bull/1770) give background on isospectral flat tori. The [survey preprint](https://arxiv.org/abs/2110.09457) is also available. The question of how many tori have one **complete** spectrum has a separate history. See [Mårdby, Chapter 3](https://research.chalmers.se/publication/549283/file/549283_Fulltext.pdf#page=33) for a discussion, including Suwa-Bier, and [Pesce](https://doi.org/10.1007/BF02567081) for explicit estimates.
- [Changxia Lin, Sections 5 and 6 (2026)](https://hexagonmath.org/2610.00559v1) uses a change of sign in a three-dimensional Gram matrix to give a lower obstruction at radius $\sqrt{3}$ times the last minimum. In squared units this factor is $3$. The equal-axis example in that work and our perturbed example with independent entries use the same two-coordinate mechanism. The upper theorem here assumes independence. For the unrestricted ternary comparison see [Sharp length cutoffs for ternary lattices, Theorem 1.3](https://doi.org/10.5281/zenodo.25620599). The unrestricted factors are $7/2$ and $3$, while the independent case here gives $3$ and $8/3$.
- The weighted sum of successive independent quadratic measurements on [pages 26 and 27](paper.pdf#page=26) is also used in the author's [Counting and stability for finite spectra of flat tori, version 1.0.0](https://doi.org/10.5281/zenodo.25666948). The present paper includes its proof, then counts integral matrices by a different argument. Reading the companion is optional.

The identification of a flat torus up to isometry is equivalent to that of its frequency lattice up to orthogonal congruence. This explains why a question expressed in terms of lengths in a Euclidean lattice can be used here. An inequality comparing lengths must be squared before it becomes an inequality comparing normalized eigenvalues.

## Where the general estimates enter

The [first covering argument](paper.pdf#page=16) uses [Regev and Stephens-Davidowitz, Theorem 6.7](https://arxiv.org/pdf/1611.05979v6#page=32) and [Klartag and Lehec, Theorem 1.2](https://arxiv.org/pdf/2412.15044v1#page=2). The former bounds the covering radius of a stable lattice in terms of an isotropic constant. The latter bounds that constant independently of dimension. The respective journal publications are [Annals of Mathematics (2024)](https://doi.org/10.4007/annals.2024.199.1.1) and [Geometric and Functional Analysis (2025)](https://doi.org/10.1007/s00039-025-00718-w). The theorem numbers refer to the linked preprint versions.

The [stability condition](https://arxiv.org/pdf/1611.05979v6#page=11) uses covolumes in the respective spans, including every nonzero sublattice. Regev and Stephens-Davidowitz use the largest isotropic constant among symmetric convex bodies in dimensions up to the lattice rank. For a symmetric isotropic body of volume one with covariance $s^2 I$, their mean squared radius per coordinate equals $s^2$. The covariance determinant definition of Klartag and Lehec gives $s$ as the isotropic constant of this body. Their uniform estimate includes nonsymmetric bodies as well.

The covering estimate controls the second term of the agreement bound on [page 17](paper.pdf#page=17), the improved determinant estimate on [page 28](paper.pdf#page=28) and the first bound for repeated lengths on [page 32](paper.pdf#page=32). The calculation for perfect forms on that page is elementary.

The sharpness check for the [count of all integral matrices](paper.pdf#page=31) uses the classical Minkowski–Siegel mass formula. See [King, Section 2](https://arxiv.org/pdf/math/0012231#page=3) and [the published paper](https://doi.org/10.1090/S0025-5718-02-01455-2). The resulting lower bound counts integral forms up to change of basis. There is no claim that every such form represents an inverse spectral solution.

The [case of one shell](paper.pdf#page=32) includes the classical problem of counting perfect forms. For this separate question see [van Woerden, Theorem 3.1](https://arxiv.org/pdf/1901.04807#page=7) and [Moshchevitin, Theorem 1](https://arxiv.org/pdf/2607.04239#page=2). The latter uses prime-index extensions of $A_n$ preserving the minimal vectors. The [coordinate construction](paper.pdf#page=14) here allows a composite index, keeps the added points farther than two, and is used with prescribed distinct observed lengths.

## Inputs and review

Both numerical examples are specified in full on [page 22](paper.pdf#page=22). They were constructed for this article. The programs need no external data, solvers or network access. One interpolates determinant polynomials and the other eliminates the unknown inner product. Both use the same geometric reduction, which needs separate mathematical review.

The author used AI assistance in research, proof development, programming, writing and testing. Review was internal and AI-assisted. The paper makes no priority claim. Citations indicate background and comparisons. No endorsement by the cited authors is implied.
