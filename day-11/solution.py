import re
from pathlib import Path


def run(program, acc=2026):
    for line in program.strip().splitlines():
        m = re.fullmatch(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", line.strip())
        add, sub, op, y = m.groups()
        if op == "<" and not acc < int(y):
            continue
        if op == ">" and not acc > int(y):
            continue
        acc = acc + int(add) if add is not None else int(sub) - acc
    return acc


def parse(program):
    for line in program.strip().splitlines():
        m = re.fullmatch(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", line.strip())
        add, sub, op, y = m.groups()
        yield add, sub, op, y


def merge(iv):
    out = []
    for lo, hi in sorted(iv):
        if out and lo <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return [tuple(i) for i in out]


def clip(iv, lo, hi):
    return [(max(a, lo), min(b, hi)) for a, b in iv if max(a, lo) <= min(b, hi)]


def count_inputs(program, target=2026):
    """Walk the program backwards, tracking the set of accumulator values as integer intervals."""
    INF = 10**30
    S = [(target, target)]
    for add, sub, op, y in reversed(list(parse(program))):
        if add is not None:
            moved = [(a - int(add), b - int(add)) for a, b in S]
        else:
            moved = [(int(sub) - b, int(sub) - a) for a, b in S]
        if op is None:
            S = merge(moved)
            continue
        y = int(y)
        run_lo, run_hi = (-INF, y - 1) if op == "<" else (y + 1, INF)
        skip_lo, skip_hi = (y, INF) if op == "<" else (-INF, y)
        S = merge(clip(moved, run_lo, run_hi) + clip(S, skip_lo, skip_hi))
    return sum(b - a + 1 for a, b in S)


def part1(data):
    return run(data)


def part2(data):
    return count_inputs(data)


if __name__ == "__main__":
    example = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
    assert run(example) == 3545
    assert count_inputs(example) == 40
    assert sum(run(example, a) == 2026 for a in range(-5000, 5000)) == 40
    data = Path(__file__).with_name("input.txt").read_text()
    print(part1(data))
    print(part2(data))
