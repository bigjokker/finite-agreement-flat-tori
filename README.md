# Finite agreement of spectra of flat tori

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25695769.svg)](https://doi.org/10.5281/zenodo.25695769)

**bigjokker · Version 1.0.0 · 26 December 2026**

[Read the paper](paper.pdf) · [Check the examples](VERIFY.md) · [Scope and related work](SOURCES.md) · [TeX source](paper.tex) · [Licenses](LICENSE.md)

## What can one more eigenvalue tell us?

Suppose a four-dimensional flat torus has volume one. Its first eighteen positive Laplace eigenvalues, divided by 4π², are the following nine numbers **each repeated twice**.

```text
1.0001  1.0002  1.0003  1.0004  1.9725  1.9726  1.9727  1.9728  1.9729
```

Exactly **5,760** isometry classes fit. Their nineteenth eigenvalues are all different. Each nineteenth value divided by 4π² is irrational. The count allows all real flat four-tori of volume one, with no assumption about symmetry or arithmetic. There is a smaller three-dimensional example with twelve answers.

Start on [page 22](paper.pdf#page=22). First we show why every possible solution has a basis given by its shortest directions. This reduces the problem to a finite question about signs, assignments of lengths and one missing inner product. Two integer calculations solve it in different ways. The [guide](VERIFY.md) works through one three-dimensional assignment.

From the extracted directory, with Python 3.10 or newer and no additional packages, run

```shell
python -I -B verify.py
```

The last line should be `PASS`. The command checks file digests, then compares both methods for each of the 5,772 assignments. The geometric reduction and the general theorems can be checked on paper.

## What changes in higher dimensions?

One *entry* in the article counts a nonzero frequency and its negative together. We keep all multiplicities, including multiples of primitive vectors. Let Y be the least squared length by which the frequency vectors span the full space.

| Which question? | Hypotheses and result | Start |
|---|---|---|
| How high do we have to listen? | If the upper triangular entries of a Gram matrix are linearly independent over the rationals, the paper gives the least universal multiple of Y that determines the lattice. The comparison lattice may be arbitrary. | [p. 2](paper.pdf#page=2) |
| What does specifying the volume save? | In dimension three the sharp factor drops from 3 to 8/3. In dimensions n ≥ 4 it changes from max(3, n/4) to max(3, (n − 1)/4). | [p. 5](paper.pdf#page=5) and [p. 8](paper.pdf#page=8) |
| How long can two different shapes agree? | For a target as above with Y less than twice its first square, the largest possible number of agreeing initial entries has logarithm n(log n − log log n)/2 + O(n). | [p. 13](paper.pdf#page=13) |
| How many answers can a finite list have? | For either volume convention the logarithm of the maximal number of isolated answers is bounded below and above by multiples of n² log n, with leading coefficients 3/2 and 9/4. The upper bound needs no independence assumption. | [p. 18](paper.pdf#page=18) and [p. 26](paper.pdf#page=26) |

A cutoff in units of Y includes **every copy** at that value. A fixed number of observations may end inside a tie. The numerical examples use this latter convention. Agreement on those initial observations does not imply agreement of complete spectra.

The [covering argument](paper.pdf#page=16) uses two published results in geometry. It gives the second term of the agreement estimate and improves an elementary upper coefficient of 11/4 to 9/4. The [last count](paper.pdf#page=31) shows that 9/4 is sharp if we keep only the determinant bound on the integral matrices used in the proof. For a bounded number of distinct values, the covering estimate and [grouping equal measurements](paper.pdf#page=32) give the upper coefficient 5/4. The single-shell proof for perfect forms is elementary. Determining the optimal coefficient for arbitrary spectral lists remains open.

## Status and reuse

The theorems are proved in the paper. The programs check the two numerical examples of [page 22](paper.pdf#page=22) and the worked case in the [guide](VERIFY.md) in exact integer arithmetic. They do not check the geometric reduction or the general estimates. Please include the page, statement and a reproducible calculation when reporting a discrepancy.

The PDF has no structure tags, which may affect screen readers. The complete TeX source [paper.tex](paper.tex) and these Markdown guides are plain text.

The author used AI assistance in research, proof development, programming, writing and testing. Review was internal and AI-assisted. There is no independent human referee report. The [citation file](CITATION.cff) identifies version 1.0.0. The [license guide](LICENSE.md) covers the article, TeX source, documentation and metadata under CC BY 4.0 and the programs under MIT.
