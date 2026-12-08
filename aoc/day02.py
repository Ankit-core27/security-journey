# Advent of Code 2026 - Day 2: Fulminating Farmland
from pathlib import Path

COLORS = "roygbv"


def part1(program):
    pos = 0          # robot starts at red
    total = 0
    for letter in program:
        if letter not in COLORS:
            continue
        target = COLORS.index(letter)
        distance = target - pos
        if distance <= 0:
            distance += 6
        total += distance
        pos = target
    return total


def part2(program):
    bag = {c: program.count(c) for c in COLORS}
    pos = 0
    total = 0
    for c in "rvbgyo":               # go backwards, colour by colour
        if bag[c] == 0:
            continue
        target = COLORS.index(c)
        arrive = target - pos
        if arrive <= 0:
            arrive += 6
        total += arrive + 6 * (bag[c] - 1)
        pos = target
    return total


if __name__ == "__main__":
    program = (Path(__file__).parent / "input02.txt").read_text().strip()
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))