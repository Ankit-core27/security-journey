# Advent of Code 2026 - Day 3
from pathlib import Path


def part1(data):
    grid = data.splitlines()
    rows=len(grid)
    cols=len(grid[0])
    counts=0
    for r in range(rows):
        for c in range(cols):
            k=1
            while r+k<rows and c+k<cols:
                if grid[r][c]=='#' and grid[r+k][c+k]=='#' and grid[r][c+k]=='#' and grid[r+k][c]=='#':
                    counts+=1
                k+=1
    return counts

def part2(data):
    # TODO: solve Part 2
    return 0


if __name__ == "__main__":
    data = (Path(__file__).parent / "input03.txt").read_text().strip()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))