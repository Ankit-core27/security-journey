# Today I Learned

## 9 Dec 2026
**Learned**
- Boilerplate: `part1()`/`part2()` return answers + `if __name__ == "__main__":` + test file
- Test-first workflow: example → test (red) → code → test (green) → real input
- Grids: `data.splitlines()` → `grid[r][c]`; stay in bounds with `r + k < rows`
- Rotated squares: side walk (a down, b right) → after turning: (b down, a left)
- `set()` = instant "is this in here?" lookups
- `enumerate()` gives index + value: `for r, row in enumerate(grid)`
- String tools: `.strip()`, `.lower()`, `.startswith()`
- Writing my own tests, incl. edge cases (spaces only, capitals)

**Bugs I made**
- Missing quote `'#` turned the rest of the line into a comment (grey text)
- `rows` vs `row` → NameError
- Mixed indentation / `return` outside function → SyntaxError
- `return 0` instead of `return amt`

**Found hard**
- AoC Day 3 Part 2 geometry (revisit with paper in vacation)

**In my own words**
- interesting concept with little hurdles
