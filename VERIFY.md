# Checking the 5,760 answers

The geometric argument and the arithmetic test address different questions. [Pages 22 and 23](paper.pdf#page=22) prove an upper bound over **all** lattices satisfying the data. [Pages 24 and 25](paper.pdf#page=24) give two integer calculations showing that this bound is attained. The scripts check those calculations. They do not decide the geometric reduction.

## 1. Replay

Unpack the full folder. In a terminal in that folder use Python 3.10 or later with its standard library. The commands below use `python`. Some installations use `python3` or `py -3`.

```shell
python -I -B verify.py
```

The expected output is

```text
File digests match: 13
n=3: 6 negative and 6 positive roots
  distinct next entries 12, rational 0
  Both methods agree on every assignment.
n=4: 2880 negative and 2880 positive roots
  distinct next entries 5760, rational 0
  Both methods agree on every assignment.
PASS
```

[verify.py](verify.py) checks the thirteen files listed in [SHA256SUMS](SHA256SUMS). Files outside the list are ignored. The digest list detects local changes. For the origin of a copy, compare its archive hash with the one supplied separately.

The signs in the output are those of the two possible missing inner products in the second calculation. The new measured squares themselves are all positive.

## 2. Try one case by hand

Use dimension three. Multiply the five entries by $M=10{,}000$ to get the integers $10001,10002,10003,19670,19671$. Put the last two on the first two edges $12,13$, leave $23$ unobserved and use positive signs. The unknown label $w$ is also in integer scale, although its value will be irrational. Multiply the Gram matrix by $2M$.

$$
B=\begin{pmatrix}
20002&333&333\\
333&20004&20005-w\\
333&20005-w&20006
\end{pmatrix}.
$$

For volume one, $F(w)=\det B-(2M)^3$ is zero. Expand the determinant to obtain

$$
F(w)=-20002w^2+800058242w-8000000020002.
$$

The signs at $19671$ and $20000$ are negative and positive, respectively. The smaller root divided by $M$ lies strictly between $1.9864402515748470$ and $1.9864402515748471$. Substitution after clearing denominators verifies the bracket. All three diagonal entries of $B/(2M)$ exceed one. The three shorter pair lengths are the two given numbers and this new one. The other lengths exceed two, apart from the three axis squares. See the diagonal bound on [page 23](paper.pdf#page=23).

## 3. Check the calculations independently

```shell
python -I -B choices.py
python -I -B roots.py
```

- [choices.py](choices.py) puts the unknown label on the same footing as all the known ones. It fixes signs at vertex 1, uses the determinant expansion and isolates each smaller root between two rational endpoints. The minimum distance between neighboring intervals is $4537/10^{16}$ in dimension four and $7111281735/10^{16}$ in dimension three. The corresponding gaps between the actual roots are strictly larger because the roots lie strictly inside their intervals.
- [roots.py](roots.py) first chooses a missing edge and a vertex away from that edge. After fixing the signs at that vertex it solves directly for the two signed inner products using the Schur complement. Integer square roots verify that neither branch gives a rational next entry. It identifies the new value as $u-\sqrt v$ by its pair of rational numbers $(u,v)$, with $v$ positive and nonsquare.
- The combined test switches the axis signs back to the first convention. For each edge assignment and sign choice it compares the two pairs $(u,v)$ exactly. Matching the totals alone would miss a misplaced value.
- The verifier also compares the source table in the paper and the introductory list in the README with the numerical inputs. It checks the two interval gaps and the worked polynomial and bracket in this guide.

## 4. Export all intervals

```shell
python -I -B choices.py --all > intervals.csv
```

Windows PowerShell 5.1 saves this redirection as UTF-16. Command Prompt and Unix shells keep the program's ASCII output unchanged.

There are 5,772 data lines plus a header. The first data line is the example above. Read `lo` and `hi` as integers and divide by `denominator` to get the normalized interval. Ordinary spreadsheet software can round these long integers. Read them as text when copying.

Edges are in lexicographic order. In four dimensions this is $12,13,14,23,24,34$. Zero in `edge_labels` locates the missing edge. Signs at the first vertex are positive. The remaining signs apply in order to the other edges. For the exported $A,D,C$, the equation is $-Aw^2+Dw+C=0$. The normalized next entry is the smaller root divided by $10{,}000$.

## 5. Rebuild the paper

Compile [paper.tex](paper.tex) with a current LaTeX distribution. The reference build uses Tectonic 0.17.0 with its packages already cached. In a fresh directory containing the source, the reference Linux command is

```shell
SOURCE_DATE_EPOCH=1798243200 TZ=UTC RAYON_NUM_THREADS=1 tectonic --only-cached --keep-logs paper.tex
```

An empty Tectonic cache cannot use this offline command. Package editions and fonts can affect layout and PDF bytes. Running the arithmetic tests requires neither LaTeX nor the network.
