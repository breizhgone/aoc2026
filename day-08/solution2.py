# After step n, the string has L0 + n(n+1)/2 characters. Step n adds n letters, and the letter at offset k in that block (0-indexed) is a copy of the letter at index 2n-2-k in the earlier string.
# For any position, you can work out which step created it. Map it back to its source position and repeat until the position falls inside the seed. Each hop roughly halves the position, so a letter takes a few dozen hops.

from math import isqrt
from pathlib import Path

params = dict(l.split(": ") for l in Path(__file__).with_name("input.txt").read_text().strip().splitlines())
seed = params["Seed"]
start = int(params["Password start"])
length = int(params["Password length"])

def char(p):  # p is a 0-indexed position
    while p >= len(seed):
        t = p - len(seed)
        n = (isqrt(8 * t + 1) - 1) // 2 + 1
        while n * (n - 1) // 2 > t: n -= 1
        while n * (n + 1) // 2 <= t: n += 1
        k = t - n * (n - 1) // 2
        p = 2 * n - 2 - k
    return seed[p]

def password(start):
    return "".join(char(start - 1 + i) for i in range(length))

print("part one:", password(start))
print("part two:", password(start + 100000000000000))
