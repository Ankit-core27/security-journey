# Advent of Code 2026 - Day 3
from pathlib import Path


def part1(data):
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])
    counts = 0
    for r in range(rows):
        for c in range(cols):
            k = 1
            while r + k < rows and c + k < cols:
                if (
                    grid[r][c] == "#"
                    and grid[r + k][c + k] == "#"
                    and grid[r][c + k] == "#"
                    and grid[r + k][c] == "#"
                ):
                    counts += 1
                k += 1
    return counts


def part2(data):
    grid = data.splitlines()
    # Remember where every tree is,as(row,col)
    trees = set()
    for r, rows in enumerate(grid):
        for c, ch in enumerate(rows):
            if ch == "#":
                trees.add((r, c))
    count = 0
    # 2 try evcery pair of trees as a first side of a square
    for r, c in trees:
        for r2, c2 in trees:
            a = r2 - r  # step down
            b = c2 - c  # steps right
            # only count each square once
            if a >= 0 and b > 0:
                # working out the other two corners (the "swap rule")
                p3 = (r + a + b, c + b - a)
                p4 = (r + b, c - a)
                if p3 in trees and p4 in trees:
                    count += 1
    return count


if __name__ == "__main__":
    data = (Path(__file__).parent / "input03.txt").read_text().strip()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
