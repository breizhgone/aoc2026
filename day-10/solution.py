import heapq
from collections import deque
from math import prod
from pathlib import Path


def bfs(grid, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


def assign(cost):
    """Min-cost assignment (Hungarian algorithm), rows <= cols."""
    n, m = len(cost), len(cost[0])
    INF = float("inf")
    u, v, p, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [INF] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    return sum(cost[p[j] - 1][j - 1] for j in range(1, m + 1) if p[j])


def solve_region(region):
    grid = region.splitlines()
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    big = 10**9
    cost = []
    for rb in robots:
        d = bfs(grid, rb)
        cost.append([d.get(s, big) for s in shelters])
    return assign(cost)


DIRS = [((1, 0), lambda p: -p[0]), ((-1, 0), lambda p: p[0]),
        ((0, 1), lambda p: -p[1]), ((0, -1), lambda p: p[1])]


def move(grid, state, d, key):
    """Broadcast one instruction; robots furthest along d move first."""
    occ = set(state)
    out = []
    for p in sorted(state, key=key):
        q = (p[0] + d[0], p[1] + d[1])
        if grid[q[0]][q[1]] != "#" and q not in occ:
            occ.discard(p)
            occ.add(q)
            p = q
        out.append(p)
    return tuple(sorted(out))


def components(grid):
    seen, comps = set(), []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != "#" and (r, c) not in seen:
                comp, stack = [], [(r, c)]
                seen.add((r, c))
                while stack:
                    p = stack.pop()
                    comp.append(p)
                    for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)):
                        if grid[q[0]][q[1]] != "#" and q not in seen:
                            seen.add(q)
                            stack.append(q)
                comps.append(comp)
    return comps


def component_tables(grid, comp):
    """Enumerate reachable joint states of one component; return (start id, trans, dist-to-goal)."""
    cs = set(comp)
    start = tuple(sorted(p for p in comp if grid[p[0]][p[1]] == "@"))
    shelters = {p for p in comp if grid[p[0]][p[1]] == "S"}
    ids = {start: 0}
    states = [start]
    trans = [[], [], [], []]
    i = 0
    while i < len(states):
        for k, (d, key) in enumerate(DIRS):
            t = move(grid, states[i], d, key)
            if t not in ids:
                ids[t] = len(states)
                states.append(t)
            trans[k].append(ids[t])
        i += 1
    rev = [[] for _ in states]
    for k in range(4):
        for u, v in enumerate(trans[k]):
            rev[v].append(u)
    INF = 10**9
    dist = [INF] * len(states)
    frontier = [u for u, st in enumerate(states) if all(p in shelters for p in st)]
    for u in frontier:
        dist[u] = 0
    n = 0
    while frontier:
        n += 1
        nxt = []
        for v in frontier:
            for u in rev[v]:
                if dist[u] == INF:
                    dist[u] = n
                    nxt.append(u)
        frontier = nxt
    return trans, dist


def solve_broadcast(region):
    grid = region.splitlines()
    tabs = []
    for comp in components(grid):
        if any(grid[r][c] == "@" for r, c in comp):
            tabs.append(component_tables(grid, comp))
    start = tuple(0 for _ in tabs)

    def h(state):
        return max(t[1][i] for t, i in zip(tabs, state))

    if len(tabs) == 1:
        return h(start)
    # A* with consistent heuristic (max of exact per-component distances)
    heap = [(h(start), 0, start)]
    g = {start: 0}
    while heap:
        _, gs, s = heapq.heappop(heap)
        if gs > g[s]:
            continue  # stale entry
        if h(s) == 0:
            return gs
        for k in range(4):
            t = tuple(tab[0][k][i] for tab, i in zip(tabs, s))
            if t not in g or g[t] > gs + 1:
                g[t] = gs + 1
                heapq.heappush(heap, (gs + 1 + h(t), gs + 1, t))


def part2(data):
    return prod(solve_broadcast(reg) for reg in data.split("\n\n"))


def part1(data):
    return prod(solve_region(reg) for reg in data.split("\n\n"))


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text().strip()
    print(part1(data))
    print(part2(data))
