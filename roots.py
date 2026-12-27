"""Independent exact count by solving on each of the 6 or 720 edge assignments.

Only signs on the *observed* edges are fixed here. Both roots of the
remaining inner product are treated. No sorting of approximate roots.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt

UNIT = 10000


def check(ok):
    if not ok:
        raise ArithmeticError("a strict certificate failed")


def reconstruct(n):
    if n == 3:
        given = [19670, 19671]
    elif n == 4:
        given = list(range(19725, 19730))
    else:
        raise ValueError("this reader is for the two examples only")

    points = range(n)
    diag = [UNIT+1+i for i in points]
    edges = list(combinations(points, 2))
    polys = set()
    records = {}
    positive = negative = 0
    rationals = 0

    for h, k in edges:
        base = [v for v in points if v != h and v != k]
        anchor = base[0]
        known = [edge for edge in edges if edge != (h, k)]
        tails = [e for e in known if anchor not in e]
        # Choose all the couplings out of the anchor negative.
        for labels in permutations(given):
            sizes = {edge: diag[edge[0]]+diag[edge[1]]-p
                     for edge, p in zip(known, labels)}
            for signs in product([1, -1], repeat=len(tails)):
                sign = dict(zip(tails, signs))

                def entry(i, j):
                    if i == j:
                        return 2*diag[i]
                    edge = tuple(sorted([i, j]))
                    return sign.get(edge, -1)*sizes[edge]

                # D and adjugate J of the complementary block C.
                i = anchor
                if n == 3:
                    D, J = entry(i, i), ((1,),)
                else:
                    j = base[1]
                    D = entry(i, i)*entry(j, j)-entry(i, j)**2
                    J = ((entry(j, j), -entry(i, j)),
                         (-entry(i, j), entry(i, i)))
                check(D > 0)

                def bilinear(x, y):
                    return sum(entry(x, z)*J[a][b]*entry(w, y)
                               for a, z in enumerate(base)
                               for b, w in enumerate(base))

                A = D*entry(h, h)-bilinear(h, h)
                B = D*entry(k, k)-bilinear(k, k)
                L = bilinear(h, k)
                # The determinant equation is (D*t-L)^2 = radicand,
                # for the signed hk entry t of the doubled integer-scale form.
                radicand = A*B - D*(2*UNIT)**n
                check(A > 0 and B > 0 and radicand > L*L)

                for branch in (-1, 1):
                    # Hidden normalized length = (U - sqrt(radicand)) / W.
                    U = D*(diag[h]+diag[k])-branch*L
                    W = D*UNIT
                    check(max(0, U-2*W)**2 < radicand <
                          (U-D*given[-1])**2 and U-D*given[-1] > 0)
                    if isqrt(radicand)**2 == radicand:
                        rationals += 1
                        key = (Fraction(U-isqrt(radicand), W),)
                    else:
                        # An irrational smaller root uniquely specifies its
                        # irreducible monic polynomial over the rationals.
                        key = (Fraction(U, W), Fraction(radicand, W*W))
                    check(key not in polys)
                    polys.add(key)
                    # Switch to the other reader's convention only now.
                    # Here branch is the sign of the actual missing product.
                    edge_sign = {e: sign.get(e, -1) for e in known}
                    edge_sign[(h, k)] = branch
                    flip = [1] + [edge_sign[0, j] for j in range(1, n)]
                    tail = tuple(flip[i]*flip[j]*edge_sign[i, j]
                                 for i, j in edges if i > 0)
                    placement = dict(zip(known, labels))
                    order = tuple(placement.get(e, 0) for e in edges)
                    check((order, tail) not in records)
                    records[order, tail] = key
                    positive += int(branch > 0)
                    negative += int(branch < 0)

    check(rationals == 0)
    check(positive == negative)
    check(len(records) == len(polys))
    check(len(polys) == (12 if n == 3 else 5760))
    print(f"n={n}: {negative} negative and {positive} positive roots")
    print(f"  distinct next entries {len(polys)}, rational {rationals}")
    return records


def main():
    reconstruct(3)
    reconstruct(4)


if __name__ == '__main__':
    main()
