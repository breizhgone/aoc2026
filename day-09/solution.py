from pathlib import Path

DIRS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
OPP = {"N": "S", "S": "N", "W": "E", "E": "W"}
SHAPES = {"|": "NS", "-": "WE", "F": "SE", "7": "SW", "L": "NE", "J": "NW"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def solve(text):
    grid = text.strip().splitlines()
    h, w = len(grid), len(grid[0])
    cand = {}
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == "#":
                continue
            cand[(r, c)] = set(SHAPES) if ch == "." else {ch}
    changed = True
    while changed:
        changed = False
        for (r, c), opts in cand.items():
            for s in list(opts):
                ok = True
                for d, (dr, dc) in DIRS.items():
                    nb = cand.get((r + dr, c + dc))
                    connects = d in SHAPES[s]
                    if nb is None:
                        ok = not connects
                    elif connects:
                        ok = any(OPP[d] in SHAPES[t] for t in nb)
                    else:
                        ok = any(OPP[d] not in SHAPES[t] for t in nb)
                    if not ok:
                        break
                if not ok:
                    opts.discard(s)
                    changed = True
    total = 0
    for (r, c), opts in cand.items():
        if len(opts) == 1:
            total += COST[next(iter(opts))] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    ex1 = "...#..\n......\nF...F.\nL..7..\n......\n...#.."
    ex2 = "F-7\n|#|\nL-J"
    ex3 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
    assert solve(ex1) == 290521, solve(ex1)
    assert solve(ex2) == 50104, solve(ex2)
    assert solve(ex3) == 1853455, solve(ex3)
    print(solve(Path(__file__).with_name("input.txt").read_text()))
