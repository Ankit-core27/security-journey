# DSA notes

## 1. Contains Duplicate (NeetCode, 9 Dec 2026)
- Problem: check whether any number appears more than once in the array; if yes return True, if no return False.
- Idea: walk the list once; for each number ask the set "seen before?" If yes return True, else add it. If the loop ends, return False.
- Set vs list: a set is like 1 key for 1 known door (hashing gives the exact locker), while a list is like 1 key and 1000 unknown doors (you try them one by one).
- Complexity: O(n) time, O(n) space. Checking with a list instead would be O(n^2).
- Where I got stuck: wrote a Java-style for loop, used `null` and `return seen` instead of True/False, indentation, forgot the check before `add`.
- Windows tip: use `python -m black` and `python -m flake8`.