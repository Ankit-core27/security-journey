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

## 7. Linux Mint setup (9 Dec 2026)
- Laptop: Lenovo IdeaPad 3, Windows 11 + Linux Mint 22.3 dual boot.
- Boot into Mint: restart → tap **F12** → choose **ubuntu** (= Linux Mint).
- Python 3.12 + venv + pip + Git 2.43 ✅ · 72 GB free.

## 8. SSH key for GitHub
- `ssh-keygen -t ed25519 -C "<my noreply email>"` → creates a key pair in `~/.ssh/`
- `id_ed25519` = PRIVATE key → never share · `id_ed25519.pub` = public → added to GitHub (Settings → SSH keys)
- Test: `ssh -T git@github.com` → "Hi Ankit-core27!"
- Concept: public-key cryptography. GitHub locks a challenge with my public key; only my private key can open it.

## 9. Fork workflow (contributing to other people's repos)
- **Fork** = my copy on GitHub · **origin** = my fork · **upstream** = original repo
- `git clone git@github.com:Ankit-core27/<repo>.git`
- `git remote add upstream https://github.com/<org>/<repo>.git`
- Push to my fork → open PR from fork to original.

## 10. venv (Linux Mint)
- `python3 -m venv venv` → `source venv/bin/activate` → prompt shows `(venv)`
- Mint blocks system-wide pip installs, so always use a venv.
- `pip install -e ".[dev]"` = editable install + dev tools.