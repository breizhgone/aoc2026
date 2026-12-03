from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()
