# Advent of Code 2026 - Day 2: Fulminating Farmland
from pathlib import Path

# Read the input file that sits next to this script
program = (Path(__file__).parent / "input02.txt").read_text().strip()

print("Number of instructions:", len(program))
print("First 10:", program[:10])

# TODO: your solution goes here