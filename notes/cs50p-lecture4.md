# CS50P Lecture 4: Libraries

Date: 11 Dec 2026
Code: `cs50p/lecture4/` (`average.py`, `generate.py`, `itunes.py`, `name.py`, `say.py`, `sayings.py`)

## What I did
- Watched Lecture 4 and typed the examples: random numbers, statistics, command-line arguments, `cowsay`, the iTunes API, and my own library (`sayings.py`).
- Pushed all 6 files to GitHub.

## Key ideas

### 1. A library is code someone else already wrote
- `import random`, `import statistics` and `import sys` come with Python.
- Third-party packages, like `cowsay` and `requests`, are installed first with `pip install <name>`.

### 2. statistics (my difficulty)
- `statistics.mean(...)` gives the average of a **list** of numbers.
```python
import statistics

print(statistics.mean([100, 90]))   # 95
```
- Pass **one list**. `statistics.mean(100, 90)` gives a TypeError, because I gave it two separate numbers instead of one list.
- The module name is `statistics`. I wrote `statics`, and Python raised a NameError. Python does not guess a name: a one-letter typo is a different, undefined name.

### 3. Command-line arguments: sys.argv
- `sys.argv` is a list of the words typed after `python`.
- `python say.py ankit` gives `sys.argv = ["say.py", "ankit"]`.
- `sys.argv[0]` is the file name. `sys.argv[1]` is the first argument, here `ankit`.
- `len(sys.argv) != 2` checks that exactly one argument was given.
- `sys.exit()` stops the program early. With a message, `sys.exit("Too few arguments")` stops and prints it.

### 4. requests: a program that acts like a browser (my difficulty)
- An **API** is a web address that returns data, not a web page.
- `requests.get(url)` sends the request and gives back a **response** object.
- The iTunes API address looks like this:
  `https://itunes.apple.com/search?entity=song&limit=1&term=weezer`
- The part after `term=` is what I search for. In my program I build the address by joining `"...&term="` and `sys.argv[1]`.
- Run it as `python cs50p\lecture4\itunes.py weezer`. If the number of arguments is wrong, the program exits silently, because of `sys.exit()` with no message.

### 5. JSON: how the answer arrives (my difficulty)
- **JSON** is text in a fixed format: `{"key": value, ...}` and `[ ... ]`. It looks like a Python dictionary and list.
- `response.json()` converts the JSON text into a real Python **dictionary**.
- `json.dumps(data, indent=2)` goes the other way: it turns a Python object into a neat, indented JSON **string**, for printing and reading.
- **`indent=2` goes inside `json.dumps(...)`**, not outside. My bug was:
  `print(json.dumps(response.json()), indent=2)`. The `)` closed `dumps` too early, so `indent` was handed to `print`, which raised a TypeError. The fix is:
  `print(json.dumps(response.json(), indent=2))`.

### 6. Reaching inside the JSON
- The response is a dictionary with a key `"results"`. Its value is a **list** of dictionaries, one per song.
- Each song dictionary has keys like `"trackName"`.
```python
o = response.json()
for result in o["results"]:
    print(result["trackName"])
```
- Read it from the outside in: `o["results"]` is the list. `result` is one song. `result["trackName"]` is that song's name.
- When I only want the first song, `limit=1` returns one item, but it is still inside a list.

### 7. Writing my own library
- Any `.py` file can be a library. `sayings.py` holds `hello` and `goodbye`.
- Another file uses it with `from sayings import goodbye`.
- The file name matters. `sayings` and `savings` are different names, so the import fails on a typo.
- A bare `main()` at the bottom of the library runs whenever the file is imported. The start button prevents that:
```python
if __name__ == "__main__":
    main()
```

## Where I got stuck
- Running a file from the wrong folder: "can't open file ... No such file or directory". Fix: `python cs50p\lecture4\<name>.py` from the repo root, or `cd` into the folder first. `dir` lists the real file names.
- File-name typos: `savings.py` instead of `sayings.py`.
- `indent=2` in the wrong place (section 5).
- `statics` instead of `statistics` (section 2).
- Typing `==python ...`. A stray `==` at the start of a command breaks it.
- Leaving an unused `import json` after changing the program. flake8 reports it.

## Glossary
- **library / module**: code in another file that I import.
- **package**: a library installed with `pip`.
- **API**: a web address that returns data.
- **request / response**: what the program sends, and what comes back.
- **JSON**: a text format for data that looks like a dictionary and a list.
- **argument**: a word typed after the file name on the command line.
- **dictionary key**: the label used to find a value, like `"trackName"`.

## Cheat sheet
```python
import statistics
print(statistics.mean([100, 90]))

import sys
if len(sys.argv) != 2:
    sys.exit("Usage: python file.py name")
print(sys.argv[1])

import json
import requests

response = requests.get("https://itunes.apple.com/search?entity=song&limit=5&term=" + sys.argv[1])
o = response.json()
for result in o["results"]:
    print(result["trackName"])

print(json.dumps(o, indent=2))
```