import sys
from pathlib import Path
sys.setrecursionlimit(100000)
from solution import DIRS, OPP, SHAPES, COST


def ok_shape(cand, r, c, s):
    for d, (dr, dc) in DIRS.items():
        nb = cand.get((r + dr, c + dc))
        connects = d in SHAPES[s]
        if nb is None:
            if connects:
                return False
        elif connects:
            if not any(OPP[d] in SHAPES[t] for t in nb):
                return False
        elif not any(OPP[d] not in SHAPES[t] for t in nb):
            return False
    return True


def propagate(cand, queue):
    queue = set(queue)
    while queue:
        k = queue.pop()
        opts = cand[k]
        bad = {s for s in opts if not ok_shape(cand, k[0], k[1], s)}
        if bad:
            opts -= bad
            if not opts:
                return False
            queue.add(k)
            for dr, dc in DIRS.values():
                n = (k[0] + dr, k[1] + dc)
                if n in cand:
                    queue.add(n)
    return True


def loops_ok(cand):
    """False if a closed loop of fixed cells does not cover every cell."""
    seen = set()
    for start, v in cand.items():
        if len(v) != 1 or start in seen:
            continue
        # walk from start in one direction
        s = next(iter(v))
        prev, cur, n = None, start, 0
        d0 = SHAPES[s][0]
        nxt = (start[0] + DIRS[d0][0], start[1] + DIRS[d0][1])
        prev, cur = start, nxt
        seen.add(start)
        n = 1
        closed = False
        while cur in cand and len(cand[cur]) == 1:
            if cur == start:
                closed = True
                break
            seen.add(cur)
            n += 1
            t = next(iter(cand[cur]))
            nx = None
            for d in SHAPES[t]:
                p = (cur[0] + DIRS[d][0], cur[1] + DIRS[d][1])
                if p != prev:
                    nx = p
            prev, cur = cur, nx
        if closed and n != len(cand):
            return False
    return True


def search(cand, queue):
    if not propagate(cand, queue) or not loops_ok(cand):
        return None
    undecided = [k for k, v in cand.items() if len(v) > 1]
    if not undecided:
        return cand
    k = min(undecided, key=lambda k: len(cand[k]))
    for s in sorted(cand[k]):
        new = {a: set(b) for a, b in cand.items()}
        new[k] = {s}
        q = [k] + [(k[0] + dr, k[1] + dc) for dr, dc in DIRS.values() if (k[0] + dr, k[1] + dc) in cand]
        res = search(new, q)
        if res:
            return res
    return None


def solve(text):
    grid = text.strip().splitlines()
    cand = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != "#":
                cand[(r, c)] = set(SHAPES) if ch == "." else {ch}
    res = search(cand, list(cand))
    return sum(COST[next(iter(v))] * (1 + r + 1000 * c) for (r, c), v in res.items())


if __name__ == "__main__":
    ex1 = "...#..\n......\nF...F.\nL..7..\n......\n...#.."
    ex2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
    assert solve(ex1) == 662985, solve(ex1)
    assert solve(ex2) == 2663193, solve(ex2)
    print(solve(Path(__file__).with_name("input.txt").read_text()))
