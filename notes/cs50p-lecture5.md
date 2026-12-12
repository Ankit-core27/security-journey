# CS50P Lecture 5: Unit Tests

Date: 2026-12-12
Files: `cs50p/lecture5/` (calculator.py, hello.py, test_calculator.py, test_hello.py)
Result: `python -m pytest cs50p\lecture5` gave 6 passed.

## Key ideas

1. **Why test:** checking your code by running it and reading `print` output works, but it is slow and you forget cases. A unit test is a small program that checks one function for you, every time, in one command.
2. **`assert`:** `assert square(2) == 4` says "this must be true". If it is true, nothing happens. If it is false, Python raises `AssertionError` and the test fails.
3. **pytest:** a library (`pip install pytest`) that finds every function whose name starts with `test_`, runs each one, and reports which passed and which failed. It keeps going after a failure, so one bad test does not hide the others.
4. **One behaviour per test function:** `test_positive`, `test_negative`, `test_zero`. When one fails, the name tells you exactly what broke.
5. **Testing for an error on purpose:** `with pytest.raises(TypeError): square("cat")` passes only if the code inside raises `TypeError`. It checks that bad input fails in the right way.
6. **Testable code returns, it does not print:** `hello()` returns `"hello, world"`, so a test can compare the value. A function that only prints gives the test nothing to compare. This is the same worker and manager idea from Lecture 1: `main()` talks to the user, the worker function does the job and returns the answer.
7. **Tests live in their own file:** `test_calculator.py` imports the function (`from calculator import square`) and tests it. The program file stays clean.
8. **Organising tests into folders (taught, not practised by me yet):** put the tests in a `test` folder, add an empty `__init__.py` file inside it, and then `pytest test` runs the whole folder.

## The structure I kept getting confused about (written out in full)

Every test file has the same three parts:

```python
import pytest                      # only needed if you use pytest.raises
from calculator import square      # 1. import the function you are testing


def test_positive():               # 2. name starts with test_
    assert square(2) == 4          # 3. assert the result is what you expect
    assert square(3) == 9
```

- The program file (`calculator.py`) holds the real code.
- The test file (`test_calculator.py`) holds the checks.
- Run the tests with `python -m pytest <path>`, not by running the test file with `python`.
- Yes, this structure repeats for every program I test: import, `test_` functions, `assert`.

## Where I got stuck

- **"I don't understand the structure of pytest."** I asked for a video that explains it. What helped: seeing it as import, then `test_` functions, then `assert`, and running my own files in Lecture 5.
- **`'pytest' is not recognized` on Windows.** pip had installed it, but Windows could not find the bare command. Fix: `python -m pytest ...`. Same fix as `python -m black` and `python -m flake8`.
- **`ERROR: file or directory not found: test_hello.py`.** I ran it from the repo root, but the file is in `cs50p\lecture5`. Fix: give the path, `python -m pytest cs50p\lecture5\test_hello.py`, or run the whole folder with `python -m pytest cs50p\lecture5`.
- **black reformatted all 4 files.** It only changes layout, not behaviour, and the tests still pass.
- **Known flaw I left:** in `hello.py`, `main()` calls `hello()` but never prints the result, so `python hello.py` shows nothing. The tests do not catch it because they only test `hello()`. The fix is `print(hello())` in `main()`. It is a good reminder that passing tests only prove what the tests check.
- **Small typo left:** the prompt in `calculator.py` says "Whats x?" without the apostrophe or a trailing space.

## Glossary

| Term | Meaning |
|---|---|
| Unit test | A small program that checks one function |
| `assert` | Says a condition must be true, or raises `AssertionError` |
| `AssertionError` | The error Python raises when an `assert` is false |
| pytest | The library that finds and runs `test_` functions |
| `test_` prefix | pytest only runs functions and files whose names start with `test_` |
| `pytest.raises(E)` | Passes only if the code inside raises error `E` |
| `__init__.py` | An empty file that lets `pytest test` treat a folder as a package |
| Return vs print | `return` gives a value back (testable), `print` only shows it (not testable) |

## Cheat sheet

| Goal | Command |
|---|---|
| Install | `pip install pytest` |
| Run all tests in a folder | `python -m pytest cs50p\lecture5` |
| Run one test file | `python -m pytest cs50p\lecture5\test_hello.py` |
| Check a value | `assert square(2) == 4` |
| Check an error | `with pytest.raises(TypeError): square("cat")` |

## Self-check (answers included)

1. **Why does `hello()` return instead of print?** A test can only compare a returned value. A printed value is gone.
2. **What does pytest run?** Only functions whose names start with `test_`, in files whose names start with `test_`.
3. **What happens if one test in a file fails?** pytest reports it and still runs the rest.

## Not done yet

- Folder layout with `test/__init__.py` was taught but not practised.
- Pset 5 (unit tests for my own pset programs) will use all of this.