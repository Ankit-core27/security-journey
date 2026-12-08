# Advent of Code 2026 - Day 2: Fulminating Farmland
from pathlib import Path

# Read the input file that sits next to this script
program = (Path(__file__).parent / "input02.txt").read_text().strip()

print("Number of instructions:", len(program))
print("First 10:", program[:10])
print(set(program))
colors = "roygbv"
pos = 0       # robot starts at red
total = 0

for letter in program:
    steps = 0
    pos=colors.index(letter)-pos
    if pos<=0:
        pos=pos+len(colors)
    total=total+abs(pos)
    pos = colors.index(letter)
print("Total distance:", total)