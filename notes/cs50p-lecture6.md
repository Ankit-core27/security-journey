# CS50P Lecture 6: File I/O

Date: 2026-12-12
Files: `cs50p/lecture6/` (names.py, students.py, students.csv)

## What I typed and what I did not

- **Typed and working:** `names.py` (reading a text file) and `students.py` (reading a CSV the manual way, with `split(",")`, then sorting by house).
- **Watched but not typed yet:** the `csv` module (`csv.reader`, `DictReader`, `DictWriter`), the `lambda` form of `sorted`, and the image example with PIL. I did not understand the CSV part well enough to type it, so the explanations below are the study material I will use to come back to it.

## Key ideas

### 1. Opening files: `open` and `with`

- `open("names.txt", "r")` opens a file. The second part is the **mode**: `"r"` reads (the default), `"w"` writes and **erases what was there**, `"a"` adds to the **end**.
- `with open(...) as file:` closes the file for me when the indented block ends. I never write `file.close()`.

```python
name = input("What's your name? ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")
```

- `file.write()` does not add a new line by itself. Without `\n`, every name runs into the next one on the same line.

### 2. Reading a file

```python
with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
```

- Looping straight over the file gives one line at a time. It is simpler than `readlines()`, which loads every line into a list first.
- Each line **keeps its `\n`** at the end. `rstrip()` removes it, otherwise `print` adds an extra blank line.

### 3. CSV: what it is

A CSV file (comma-separated values) stores one record per line, with the values separated by commas:

```
Hermione,Gryffindor
Harry,Gryffindor
Ron,Gryffindor
Draco,Slytherin
```

### 4. The manual way and where it breaks (this is what `students.py` does)

```python
students = []
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)
```

- `split(",")` cuts the line at every comma and gives a list. `name, house = ...` unpacks the two pieces.
- Each student becomes a **dictionary** and goes into the `students` list. That list **must exist first** (`students = []`), otherwise `append` fails with `NameError`.
- **It breaks when a value contains a comma.** For example, `Harry,"Number Four, Privet Drive"` splits into **three** pieces, and unpacking into two names gives `ValueError: too many values to unpack`.

### 5. `csv.reader`: the fix for commas inside values

```python
import csv

with open("homes.csv") as file:
    reader = csv.reader(file)
    for row in reader:
        print(f"{row[0]} lives at {row[1]}")
```

- `csv.reader` understands quotes. A comma inside quotation marks is treated as part of the value, not as a separator.
- Each `row` is a **list**. For the Harry line, `row` is `['Harry', 'Number Four, Privet Drive']`. I reach the pieces by **position**: `row[0]`, `row[1]`.
- **The weak point:** if the columns are ever reordered, `row[0]` silently means something different.

### 6. `csv.DictReader`: read rows by column name

When the first line of the file is a header like `name,home`:

```python
import csv

with open("homes.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['name']} lives at {row['home']}")
```

- `DictReader` uses the **header line as the keys**, so each `row` is a **dictionary**: `{'name': 'Harry', 'home': 'Number Four, Privet Drive'}`.
- I access values by name (`row["home"]`), not by position. The program now depends on the header, not on column order. This is the safer way.
- The header line itself is not returned as a row. It only supplies the keys.

### 7. `csv.DictWriter`: write rows from dictionaries

```python
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
```

- Opening with `"a"` means I add one row at the end. `"w"` would erase the whole file first.
- `fieldnames` is the list of column names, in order. `writerow` takes **one dictionary** and writes it as one line.
- The `csv` module handles quoting for me, so a value with a comma is saved correctly.
- (Extra, not in the lecture: `writer.writeheader()` writes the header row when I create a new file.)

### 8. Sorting a list of dictionaries

```python
def get_house(student):
    return student["house"]


for student in sorted(students, key=get_house):
    print(f"{student['name']} is in {student['house']}")
```

- `sorted(list, key=function)` calls the function on every item and sorts by what it returns.
- Pass the function **without brackets**: `key=get_house`. With brackets (`get_house()`), I would call it right there instead of handing it over.
- **`lambda` is a one-line function with no name.** The same sort can be written `sorted(students, key=lambda student: student["name"])`. Use a named function when the logic is longer.

### 9. Binary files and images (PIL)

- A **binary file** holds raw bytes, not readable text: images, audio and other data.
- The **Pillow** library (`PIL`) opens images: `Image.open(path)`.
- The lecture's `costumes.py` takes image paths from the command line (`sys.argv[1:]`), opens each, then saves the first image as an **animated GIF** with the others added after it. `duration` sets the time per frame and `loop=0` makes the animation repeat forever.
- Install it first: `pip install pillow`.

## Where I got stuck

1. **`FileNotFoundError: students.csv`.** VS Code's Run button started the program from the repo root, so `open("students.csv")` looked in the wrong folder. Fix: `cd cs50p\lecture6` first, then `python students.py`.
2. **`students.csv` was empty (0 bytes).** I had created the file but never saved any rows. Create and save are different things.
3. **`NameError: name 'students' is not defined`.** I called `students.append(...)` before creating the list. The empty list `students = []` has to come first.
4. **The CSV module (`csv.reader`).** I did not understand it while watching, so I did not type that part. Sections 4 to 7 above explain it. The two points to re-check when I come back: why `csv.reader` exists (a comma inside quotes breaks `split(",")`), and what a `row` looks like (a **list** with `csv.reader`, a **dictionary** with `DictReader`).
5. **A stray `names.txt` appeared in the repo root** because a program ran from the wrong folder. It is not committed.

## Known flaws I left in the pushed code

- `names.py`: the list `names = []` is never filled and `names.txt` is empty, so the program prints nothing. The writing code is commented out. It never finished the lecture's "sorted names" example.
- Both files were reformatted by black.

## Glossary

| Term | Meaning |
|---|---|
| `open(file, mode)` | Opens a file for reading, writing or appending |
| Mode `"r"` / `"w"` / `"a"` | Read (default) / write and erase / add to the end |
| `with ... as file:` | Opens a file and closes it automatically at the end of the block |
| `rstrip()` | Removes the trailing newline (and spaces) from a line |
| CSV | A text file of rows, with values separated by commas |
| `csv.reader` | Reads a CSV and gives each row as a **list** |
| `csv.DictReader` | Reads a CSV with a header and gives each row as a **dictionary** |
| `csv.DictWriter` | Writes dictionaries to a CSV file, one row at a time |
| `fieldnames` | The column names for `DictWriter`, in order |
| `sorted(x, key=f)` | Sorts `x` by whatever `f` returns for each item |
| `lambda` | A short, unnamed one-line function |
| Binary file | A file of raw bytes, such as an image |
| `sys.argv` | The list of words typed after the program name on the command line |
| Pillow / PIL | The library for opening and saving images |

## Cheat sheet

| Goal | Code |
|---|---|
| Read all lines | `for line in file: print(line.rstrip())` |
| Add a line | `open("names.txt", "a")` then `file.write(f"{name}\n")` |
| Split a simple CSV line | `name, house = line.rstrip().split(",")` |
| Read CSV safely by position | `csv.reader(file)` then `row[0]`, `row[1]` |
| Read CSV by column name | `csv.DictReader(file)` then `row["name"]` |
| Write a CSV row | `csv.DictWriter(file, fieldnames=[...]).writerow({...})` |
| Sort dictionaries | `sorted(students, key=lambda s: s["name"])` |
| Run a file in its own folder | `cd cs50p\lecture6` then `python students.py` |

## Self-check (answers included)

1. **Why does `students.py` use `split(",")` and not `csv.reader`?** The data is simple, with no commas inside values. `csv.reader` is the safer choice once a value can contain a comma.
2. **What is the difference between `csv.reader` and `DictReader`?** `reader` gives each row as a list, so I use positions. `DictReader` uses the header line and gives each row as a dictionary, so I use column names.
3. **What does mode `"w"` do that `"a"` does not?** `"w"` erases the file's existing contents first. `"a"` keeps them and adds to the end.
4. **Why is it `key=get_house` and not `key=get_house()`?** `sorted` has to call the function itself on each item. Brackets would run it immediately instead of passing it.

## Not done yet

- Type `csv.reader`, `DictReader` and `DictWriter` programs myself and explain them back.
- Type the `lambda` sorting example.
- The PIL / `costumes.py` example (needs `pip install pillow`).
- Fix `names.py` so it fills the list and prints sorted names.