"""Verify this edition's files from any directory, then replay examples."""
from fractions import Fraction
import hashlib
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parent


def verify_files():
    seen = set()
    for line in (ROOT / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        value, name = line.split('  ', 1)
        file = ROOT / name
        if (name in seen or name.startswith('/') or '\\' in name or
                '..' in file.parts or file.is_symlink() or
                ROOT not in file.resolve().parents):
            raise ValueError('Invalid manifest entry: ' + name)
        if hashlib.sha256(file.read_bytes()).hexdigest() != value:
            raise ValueError('File differs: ' + name)
        seen.add(name)
    required = {'paper.pdf', 'paper.tex', 'README.md', 'CITATION.cff',
                'LICENSE.md', 'SOURCES.md', 'VERIFY.md', 'LICENSES/MIT.txt',
                'LICENSES/CC-BY-4.0.txt', '.gitattributes', 'verify.py',
                'choices.py', 'roots.py'}
    if seen != required:
        raise ValueError('Incomplete or different manifest')
    print('File digests match:', len(seen))


def check_printed_examples(data, n, rows, denominator):
    """Compare the calculated examples with their source tables."""
    tex = (ROOT / 'paper.tex').read_text(encoding='utf-8')
    table = tex.split('given list of sign pairs', 1)[-1].split(r'\end{array}', 1)[0]
    printed = list(map(int, re.findall(r'\b\d+\b', table)))
    inputs = [list(data[k][0] + data[k][1]) for k in (3, 4)]
    if printed != [3] + inputs[0] + [4] + inputs[1]:
        raise ArithmeticError('The input table in the paper differs.')
    guide = (ROOT / 'VERIFY.md').read_text(encoding='utf-8')
    gap = min(y[0] - x[1] for x, y in zip(rows, rows[1:]))
    dimension = {3: 'three', 4: 'four'}[n]
    text = '$' + str(gap) + '/10^{16}$ in dimension ' + dimension
    if text not in guide or denominator != 10**16:
        raise ArithmeticError(('Interval gap in the guide', n))
    if n == 3:
        lo, hi, _, _, a, d, c = rows[0]
        polynomial = '-{}w^2+{}w{}.'.format(a, d, c)
        bracket = ' and '.join('$1.' + str(x - denominator) + '$' for x in (lo, hi))
        if polynomial not in guide or bracket not in guide:
            raise ArithmeticError('Worked example in the guide')
    if n == 4:
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        start = readme.split('```text', 1)[-1].split('```', 1)[0]
        expected = ['{}.{:04d}'.format(*divmod(x, 10000)) for x in inputs[1]]
        if start.split() != expected:
            raise ArithmeticError('The introductory example differs.')


def main():
    if len(sys.argv) != 1:
        raise SystemExit('Run verify.py with no arguments.')
    verify_files()
    by_interval = runpy.run_path(str(ROOT / 'choices.py'))
    by_edge = runpy.run_path(str(ROOT / 'roots.py'))
    scale = by_interval['M']
    for n in (3, 4):
        records = by_edge['reconstruct'](n)
        rows = by_interval['rows'](n)
        check_printed_examples(by_interval['DATA'], n, rows, by_interval['R'])
        for _, _, order, tail, a, d, c in rows:
            # Identify (D - sqrt(D^2 + 4AC))/(2AM) by two rationals.
            key = (Fraction(d, 2*a*scale),
                   Fraction(d*d + 4*a*c, (2*a*scale)**2))
            if records.pop((order, tail), None) != key:
                raise ArithmeticError(('Root mismatch', n, order, tail))
        if records:
            raise ArithmeticError('Unmatched assignments')
        print('  Both methods agree on every assignment.')
    print('PASS')


if __name__ == '__main__':
    main()
