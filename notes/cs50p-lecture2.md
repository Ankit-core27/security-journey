# CS50P Lecture 2: Loops

Date: 10 Dec 2026
Code: `cs50p/lecture2/` (`cat.py`, `hogwarts.py`, `mario.py`)

## What I did
- Watched the whole of Lecture 2 and typed every example myself.
- Wrote `cat.py` (ask until valid, then meow), `hogwarts.py` (list, dict, list of dicts) and `mario.py` (nested loops).

## Key ideas

### 1. while loop
- Repeats as long as the condition is True.
- Something inside must change, like `i += 1`. If nothing changes, it becomes an **infinite loop**.

### 2. for loop and range
- A `for` loop runs once for each item in a sequence.
- `range(3)` gives `0, 1, 2`. It starts at 0 and stops before 3.
- `for _ in range(n)` means "repeat n times and I don't need the counter". The `_` is a throwaway name.

### 3. while True + return (the "ask until valid" pattern)
- `while True` keeps asking forever.
- The only way out is `return n`, and it only runs when the input is valid (`n > 0`).
- `return` leaves the loop **and** the function. In `cat.py`, wrong input just loops again.

### 4. Looping over a dictionary gives the keys
- `for student in students` puts only the **keys** into `student`.
- To get the value, use the key: `students[student]`.

### 5. List of dictionaries
- A list of dicts stores several details per student: name, house, patronus.
- `None` means "no value" (Draco has no patronus).

### 6. Nested loops and print(end="")
- `print("#", end="")` stops `print` from adding the **new line**, so the next `#` stays on the same row.
- A bare `print()` after the inner loop moves to the **next row**.
- Outer loop = rows. Inner loop = bricks in a row.

## Where I got stuck
- Missing closing quote in a dictionary string: `"house": "Gryffindor, "patronus"`. Each string needs its own opening and closing quote, and the comma goes outside.
- Wrapping `int(...)` around the whole result of `.split(" ")`. Split first, then convert each piece.
- Thinking `end=""` removes spaces. It removes the **new line**.
- Thinking `break` stops the loop in `cat.py`. It is `return n`.
- Writing `y == '+' or '-'`. It is always True. Write `y == "+" or y == "-"`, or use one branch per case.

## Glossary
- **iterate**: go through items one by one.
- **iterable**: something you can iterate over, like a string, list or dict.
- **infinite loop**: a loop that never stops.
- **key / value**: a dictionary pair. The key is the label and the value is the data.
- **nested loop**: a loop inside another loop.
- **`_`**: a name for a variable I don't need.

## Cheat sheet
```python
# ask until valid
while True:
    n = int(input("n: "))
    if n > 0:
        return n

# repeat n times
for _ in range(n):
    print("meow")

# dictionary: keys only
for student in students:
    print(student, students[student])

# a row of bricks, then a new line
for _ in range(size):
    print("#", end="")
print()
```