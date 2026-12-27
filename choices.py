"""Count the possible next eigenvalues in the two examples, using integers only.

Run as  python -I -B choices.py
Use --all to print all disjoint rational brackets as CSV.
"""
from itertools import combinations, permutations, product
from math import factorial, isqrt, prod
import sys

M = 10_000                     # divide input labels by M
R = 10**16                     # divide bracket endpoints by R
DATA = {
    3: ((10001, 10002, 10003), (19670, 19671), 1986, 1988),
    4: ((10001, 10002, 10003, 10004),
        (19725, 19726, 19727, 19728, 19729), 1986, 1993),
}


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def determinant_terms(n):
    """Signs and positions for the ordinary expansion of a determinant."""
    for perm in permutations(range(n)):
        inversions = sum(a > b for a, b in combinations(perm, 2))
        yield (-1)**inversions, tuple(enumerate(perm))


def isolate(A, D, C, last):
    """Isolate the smaller root of -A*w^2 + D*w + C at scale w/M."""
    def scaled(num, den=1):
        return (-A*num + D*den)*num + C*den*den

    require(A > 0 and scaled(last) < 0 < scaled(2*M), "wrong endpoint signs")
    disc = D*D + 4*A*C
    require(disc > 0, "no distinct real roots")
    # The ceiling of the scaled square root gives the exact lower integer.
    k = isqrt(disc*R*R)
    if k*k != disc*R*R:
        k += 1
    lo = (R*D - k) // (2*A*M)
    hi = lo + 1
    require(last*R < lo*M and hi < 2*R, "root outside the allowed interval")
    require(scaled(lo*M, R) <= 0 < scaled(hi*M, R), "bracket failed")
    return lo, hi


def rows(n):
    axes, labels, low, high = DATA[n]
    require(len(axes) == n and all(M < x <= M+10 for x in axes),
            "wrong axis scale")
    require(all(19600 < x < 2*M for x in labels), "wrong pair scale")
    require(tuple(sorted(set(axes + labels))) == axes + labels, "bad labels")
    edges = tuple(combinations(range(n), 2))
    b = len(edges)
    require(b == len(labels) + 1, "need one hidden label")
    terms = tuple(determinant_terms(n))
    B = [[2*axes[i] if i == j else 0 for j in range(n)] for i in range(n)]
    results = []
    for assignment in permutations(labels + (0,)):
        for tail in product((-1, 1), repeat=b-n+1):
            # The edges out of vertex 0 come first and their signs are fixed.
            signs = (1,)*(n-1) + tail
            for (i, j), p, s in zip(edges, assignment, signs):
                if p == 0:
                    h, k, sign = i, j, s
                else:
                    B[i][j] = B[j][i] = s*(axes[i] + axes[j] - p)

            def F(w):
                B[h][k] = B[k][h] = sign*(axes[h] + axes[k] - w)
                return sum(c*prod(B[i][j] for i, j in terms_p)
                           for c, terms_p in terms) - (2*M)**n

            f0, f1, f2 = F(0), F(1), F(2)
            A, remainder = divmod(2*f1 - f0 - f2, 2)
            require(not remainder, "quadratic interpolation failed")
            D = f1 - f0 + A
            lo, hi = isolate(A, D, f0, labels[-1])
            require(low*R < 1000*lo and 1000*hi < high*R, "range failed")
            results.append((lo, hi, assignment, tail, A, D, f0))
    results.sort()
    require(len(results) == factorial(b)*2**(b-n+1), "missing assignments")
    require(all(x[1] < y[0] for x, y in zip(results, results[1:])),
            "two brackets touch or overlap")
    return results


def main(args):
    if args not in ([], ["--all"]):
        raise SystemExit("usage: choices.py [--all]")
    if args:
        print("n,lo,hi,denominator,edge_labels,remaining_signs,A,D,C")
    for n in (3, 4):
        result = rows(n)
        if args:
            for lo, hi, labels, tail, a, d, c in result:
                print(n, lo, hi, R, " ".join(map(str, labels)),
                      " ".join(map(str, tail)), a, d, c, sep=",")
        else:
            gap = min(y[0]-x[1] for x, y in zip(result, result[1:]))
            print(f"n={n}: {len(result)} disjoint intervals")
            print(f"  next entry between {result[0][0]}/{R} and {result[-1][1]}/{R}")
            print(f"  all gaps greater than {gap}/{R}")
    if not args:
        print("All endpoint, interval and count tests passed.")


if __name__ == "__main__":
    main(sys.argv[1:])
