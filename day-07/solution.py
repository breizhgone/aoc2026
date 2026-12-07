import re
from fractions import Fraction as F
from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()

# Every instruction is a linear equation over the coordinates (x and y are
# solved together). Part 1 only needs forward propagation, but X is only
# pinned down by combining equations backwards, so solve the whole system
# with exact Gauss-Jordan elimination.
rows = []
for line in data.splitlines():
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        rows.append(({m[1]: F(1)}, [F(m[2]), F(m[3])]))
    elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
        d = {m[1]: F(1)}
        d[m[4]] = d.get(m[4], 0) - 1
        rows.append((d, [F(m[2]), F(m[3])]))
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        d = {}
        for n, c in ((m[1], 2), (m[2], -1), (m[3], -1)):
            d[n] = d.get(n, 0) + c
        rows.append((d, [F(0), F(0)]))


def sub(row, pivot, f):
    """row -= f * pivot"""
    d, b = row
    pd, pb = pivot
    for k, v in pd.items():
        nv = d.get(k, 0) - f * v
        if nv == 0:
            d.pop(k, None)
        else:
            d[k] = nv
    b[0] -= f * pb[0]
    b[1] -= f * pb[1]


pivots = {}
for d, b in rows:
    row = ({k: F(v) for k, v in d.items() if v != 0}, b)
    for k in list(row[0]):
        if k in pivots and k in row[0]:
            sub(row, pivots[k], row[0][k])
    if not row[0]:
        continue
    k = min(row[0])
    c = row[0][k]
    row[0].update({n: v / c for n, v in row[0].items()})
    row[1][0] /= c
    row[1][1] /= c
    for p in pivots.values():
        if k in p[0]:
            sub(p, row, p[0][k])
    pivots[k] = row


def locate(name):
    d, (x, y) = pivots[name]
    assert list(d) == [name], f"{name} is not uniquely determined"
    return f"{x},{y}"


print(locate("SHOVEL"))
print(locate("X"))
