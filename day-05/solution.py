import re
from pathlib import Path


def press(v, b):
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return v // 10
    if "->" in b:
        a, c = b.split("->")
        return int(str(v).replace(a, c))
    if b[0] == "*":
        return v * int(b[1:])
    if b[0] == "/":
        return v // int(b[1:])
    return int(str(v) + b) if v else int(b)


def solve(text, presses=3):
    buttons = re.findall(r"\[([^\]]+)\]", text)
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    return sum(seen)


def solve2(text, limit=9999):
    buttons = re.findall(r"\[([^\]]+)\]", text)
    seen = {0}
    todo = [0]
    while todo:
        v = todo.pop()
        for b in buttons:
            n = press(v, b)
            if n <= limit and n not in seen:
                seen.add(n)
                todo.append(n)
    return sum(seen)


if __name__ == "__main__":
    assert solve("[9] [*9] [/2] [1->9] [oct] [bksp]") == 4268
    assert solve2("[9] [*9] [/2] [1->9] [oct] [bksp]") == 35332647
    text = Path(__file__).with_name("input.txt").read_text()
    print(solve(text))
    print(solve2(text))
