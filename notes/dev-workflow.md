# Dev Workflow Notes (learned 9 Dec 2026)

## 1. Git contribution workflow
1. `git checkout main` → `git pull`        (start from latest code)
2. `git checkout -b type/name`             (one branch per change)
3. Write the code
4. `python -m black <folder>` + `python -m flake8 <folder>`   (style)
5. `python -m pytest <folder> -v`          (logic)
6. `git add .` → `git commit -m "type: message"`
7. `git push -u origin type/name`
8. Open PR on GitHub: **What** + **How I tested**
9. Squash and merge → Delete branch
10. `git checkout main` → `git pull` → `git branch -D type/name`

**Why pull?** The merge happens on GitHub, which creates a new commit my laptop doesn't have yet.

## 2. Conventional Commits
| Prefix | Use for |
|---|---|
| `fix:` | bug fix |
| `feat:` | new feature |
| `docs:` | documentation |
| `test:` | tests |
| `style:` | formatting only |
Link an issue: `fixes: #123`

## 3. pytest basics
- Test files and functions must start with `test_` (pytest finds them automatically).
- `assert x == y` → test fails if false.
- Code must `return` values (not just `print`) to be testable.
- `if __name__ == "__main__":` → only runs when I run the file directly, skipped on import.
- Run: `python -m pytest aoc -v` → "2 passed"
- Failure `assert 16 == 17` = code returned 16, test expected 17.

## 4. Linters
- **flake8** = finds style problems (`file:line:col: CODE message`). No output = clean.
- **black** = auto-formats code.
- Example: `W292 no newline at end of file` → fixed by black.

## 5. My PRs (practice on security-journey)
- PR #1 `docs:` README structure
- PR #2 `test:` pytest tests for AoC Day 2
- PR #3 `style:` black formatting

## 6. Git identity
`git config --global user.email "273948686+Ankit-core27@users.noreply.github.com"`
Needed on every new machine (incl. Linux Mint), or commits won't count on GitHub.