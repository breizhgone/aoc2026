from collections import Counter
from math import prod
from pathlib import Path

ids = list(map(int, Path(__file__).with_name("input.txt").read_text().split()))
most_common = [number for number, _ in Counter(ids).most_common(3)]

print(prod(most_common))

counts = Counter(ids)

less_common = sorted(
    counts.items(),
    key=lambda item: item[1],
)[:3]

print(less_common)

numbers = [number for number, _ in less_common]

print(prod(numbers))

