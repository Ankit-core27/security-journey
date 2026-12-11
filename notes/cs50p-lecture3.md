# CS50P Lecture 3: Exceptions

Date: 11 Dec 2026
Code: `cs50p/lecture3/number.py`

## What I did
- Watched Lecture 3 and typed the example into `number.py`.
- The file holds the final version: `get_int(prompt)`, which keeps asking until the user types a valid integer.

## Key ideas

### 1. Exceptions are problems that happen while a program runs
- A **SyntaxError** is a mistake in how the code is written, like a missing quote. Python refuses to run the program at all.
- A **runtime error** happens while the program runs, often because of unexpected user input.
- Example: `int("cat")` raises a **ValueError**, because "cat" cannot become a number.

### 2. try and except
- `try:` holds the risky code. `except ValueError:` says what to do if that error happens.
- Put as few lines as possible inside `try`.
- Catch a specific error, like `ValueError`. A bare `except` would also hide bugs I did not expect.

### 3. NameError
- If the conversion fails inside `try`, the variable never gets a value.
- Using that variable later, outside the `try`, gives a **NameError**.

### 4. else
- `else` runs only when **no** exception happened.

### 5. while True + try (ask until valid)
- `while True` keeps asking.
- If the input is bad, the `except` block runs, and the loop goes round again.
- If the input is good, the loop ends, either with `break` or by returning from inside `try`.

### 6. get_int: the reusable version
- Put the logic in a function so any program can reuse it.
- `return int(input(prompt))` inside `try` is the shortest version.
- Passing `prompt` as a parameter lets me reuse it with different questions.

### 7. pass
- `pass` means "do nothing".
- In `except ValueError: pass`, the error is ignored silently, and the loop simply asks again.

## Where I got stuck
- I skipped the end-of-lecture quiz, so exceptions are **not tested yet**. I will re-check them when Pset 3 starts.

## Glossary
- **exception**: an error that happens while the program runs.
- **SyntaxError**: the code is written wrongly, so it cannot start.
- **ValueError**: the value has the right type but cannot be used, like `int("cat")`.
- **NameError**: a variable is used before it has a value.
- **try / except / else**: try risky code, handle the error, run this only if there was no error.
- **pass**: do nothing.

## Cheat sheet
```python
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass
```