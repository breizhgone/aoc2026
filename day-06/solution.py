from collections import defaultdict
from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()

adj = defaultdict(set)
for line in data.splitlines():
    a, rest = line.split("-")
    for b in rest.split(","):
        adj[int(a)].add(int(b))
        adj[int(b)].add(int(a))

n = int(round(len(adj) ** 0.5))
assert n * n == len(adj), "lights do not form a square grid"


def build_grid():
    corner = min(k for k, v in adj.items() if len(v) == 2)
    first = sorted(adj[corner])[0]
    # first row: walk along the border (border nodes have degree <= 3)
    row, seen = [corner, first], {corner, first}
    while len(row) < n:
        nxt = [x for x in adj[row[-1]] if x not in seen and len(adj[x]) <= 3]
        row.append(nxt[0])
        seen.add(nxt[0])
    grid = [row]
    for _ in range(n - 1):
        new = []
        for x in grid[-1]:
            below = [y for y in adj[x] if y not in seen]
            new.append(below[0])
        seen.update(new)
        grid.append(new)
    return grid


grid = build_grid()
# sanity check: every adjacent grid pair is connected
for i in range(n):
    for j in range(n):
        if j + 1 < n:
            assert grid[i][j + 1] in adj[grid[i][j]]
        if i + 1 < n:
            assert grid[i + 1][j] in adj[grid[i][j]]

print("Part 1:", grid[n // 2][n // 2])


# Part 2: find the rotation/flip (plus shift) that puts lights 1, 2, 3 at the given spots
pos = {v: (c, r) for r, row in enumerate(grid) for c, v in enumerate(row)}
targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
transforms = [
    lambda x, y: (x, y), lambda x, y: (-x, y), lambda x, y: (x, -y), lambda x, y: (-x, -y),
    lambda x, y: (y, x), lambda x, y: (-y, x), lambda x, y: (y, -x), lambda x, y: (-y, -x),
]
for t in transforms:
    p1 = t(*pos[1])
    dx, dy = targets[1][0] - p1[0], targets[1][1] - p1[1]
    place = lambda k: (t(*pos[k])[0] + dx, t(*pos[k])[1] + dy)
    if all(place(k) == targets[k] for k in targets):
        print("Part 2: %d,%d" % place(2026))
        break

width = len(str(max(adj)))
for r in grid:
    print(" ".join(str(x).rjust(width) for x in r))
