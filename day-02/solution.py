from collections import Counter
from pathlib import Path

COLORS = "roygbv"


def distance(program: str) -> int:
    pos, total = 0, 0
    for c in program:
        step = (COLORS.index(c) - pos) % 6 or 6
        total += step
        pos = (pos + step) % 6
    return total


assert distance("obbvb") == 16
assert distance("roygbv") == 11
assert distance("vbgyor") == 30
assert distance("vvvvvv") == 35

print(distance(Path(__file__).with_name("input.txt").read_text().strip()))


def furthest(program: str) -> int:
    left = Counter(program)
    pos, total = 0, 0
    while left:
        step, idx = max(
            ((COLORS.index(c) - pos) % 6 or 6, COLORS.index(c)) for c in left
        )
        total += step
        pos = idx
        color = COLORS[idx]
        left[color] -= 1
        if not left[color]:
            del left[color]
    return total


assert furthest("rybryb") == 32
assert furthest("vrvbvg") == 33
assert furthest("groovyyoyo") == 55
assert furthest("roygbvroygbvroygbv") == 103

print(furthest(Path(__file__).with_name("input.txt").read_text().strip()))
