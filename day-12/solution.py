import heapq
from collections import deque
from pathlib import Path

INF = 10**30
# sides: 0 top, 1 right, 2 bottom, 3 left
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def parse(text):
    lines = [l for l in text.split("\n") if l]
    rooms, i, n = {}, 0, None
    while i < len(lines):
        name = lines[i][6]
        i += 1
        if n is None:
            k = i
            while k < len(lines) and not lines[k].startswith("Room"):
                k += 1
            n = (k - i) // 2
        rooms[name] = (lines[i:i + n], lines[i + n:i + 2 * n])
        i += 2 * n
    return rooms, n


def tile(m, n):
    """4x4 distances between the four doors of a mundane room."""
    doors = [
        (0, m[0].index(".")),
        (next(r for r in range(n) if m[r][n - 1] == "."), n - 1),
        (n - 1, m[n - 1].index(".")),
        (next(r for r in range(n) if m[r][0] == "."), 0),
    ]
    table = []
    for src in doors:
        dist = {src: 0}
        q = deque([src])
        while q:
            x, y = q.popleft()
            for dx, dy in MOVES:
                u, v = x + dx, y + dy
                if 0 <= u < n and 0 <= v < n and m[u][v] == "." and (u, v) not in dist:
                    dist[(u, v)] = dist[(x, y)] + 1
                    q.append((u, v))
        table.append([dist.get(d, INF) for d in doors])
    return table


def compose(grid, tabs, n):
    """Door-to-door table of a room whose n*n cells are rooms with tables `tabs`.

    Returns (table, dijkstra); nodes are (row, col, side) doors of child rooms.
    """
    def dijkstra(sources):
        dist = {s: 0 for s in sources}
        heap = [(0, s) for s in sources]
        heapq.heapify(heap)
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            i, j, s = u
            nxt = [((i, j, t), tabs[grid[i][j]][s][t]) for t in range(4) if t != s]
            a, b = i + MOVES[s][0], j + MOVES[s][1]
            if 0 <= a < n and 0 <= b < n:
                nxt.append(((a, b, (s + 2) % 4), 1))
            for v, w in nxt:
                if d + w < dist.get(v, INF):
                    dist[v] = d + w
                    heapq.heappush(heap, (d + w, v))
        return dist

    c = n // 2
    outer = [(0, c, 0), (c, n - 1, 1), (n - 1, c, 2), (c, 0, 3)]
    table = []
    for o in outer:
        d = dijkstra([o])
        table.append([d.get(p, INF) for p in outer])
    return table, dijkstra


def solve(text, expansions=8, start="T"):
    rooms, n = parse(text)
    tabs = {k: tile(v[1], n) for k, v in rooms.items()}
    for _ in range(expansions):
        tabs = {k: compose(v[0], tabs, n)[0] for k, v in rooms.items()}
    _, dijkstra = compose(rooms[start][0], tabs, n)
    d = dijkstra([(i, 0, 3) for i in range(n)])
    return min(d.get((i, n - 1, 1), INF) for i in range(n))


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    print(solve(data))
