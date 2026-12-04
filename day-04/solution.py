from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()
def period(s):
    for p in range(1, len(s) + 1):
        if all(len({c for c in s[r::p] if c != "?"}) <= 1 for r in range(p)):
            return p
if __name__ == "__main__":
    print(sum(period(l) for l in data.splitlines()))


    print(period(data.replace("\n", "")))
