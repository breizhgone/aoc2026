from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()
trees = {(x, y) for y, row in enumerate(data.splitlines()) for x, c in enumerate(row) if c == "#"}


def count_squares(trees):
    # Grid-aligned squares: top-left corner (x, y), side d > 0.
    n = 0
    for (x, y) in trees:
        for (x2, y2) in trees:
            d = x2 - x
            if d > 0 and y2 == y and (x, y + d) in trees and (x2, y + d) in trees:
                n += 1
    return n


def count_rotated(trees):
    # Any-orientation squares: each is found once per directed edge, i.e. 4 times.
    n = 0
    for (x, y) in trees:
        for (x2, y2) in trees:
            dx, dy = x2 - x, y2 - y
            if (dx, dy) != (0, 0) and (x - dy, y + dx) in trees and (x2 - dy, y2 + dx) in trees:
                n += 1
    return n // 4


if __name__ == "__main__":
    print(count_squares(trees))
    print(count_rotated(trees))
