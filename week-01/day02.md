# Day 2 — Dec 2, 2026

## Done
- Redid TryHackMe Offensive Security Intro + rewatched AoC Day 1
- Git set up on laptop: clone, add, commit, push
- GitHub Skills: Introduction to GitHub (branch → commit → PR → merge)
- CS50P Lecture 0 (functions, variables) + Problem Set 0 (all 5 problems)
- OverTheWire Bandit levels 0–5

## Learned: Python
- input() always returns a str → use int()/float() to do math
- f-strings: f"Hello, {name}"
- return gives a value back to the code that called the function; print only shows it
- Variables inside a function only exist inside it (scope)
- Indentation matters: def at the left, function body 4 spaces in
- String methods: .lower(), .replace(), .strip(), .title()
- Don't name variables str (it's a built-in)

## Learned: Linux (Bandit)
- ssh user@host -p port → log into a remote server
- ls → list files | ls -a → include hidden files (names starting with .)
- cat file → read a file
- cd folder → go into a folder
- ./filename → the file in this folder (fixes names starting with -)
- "quotes" → keep a filename with spaces together
- file ./* → show the type of every file (look for ASCII text)
- find folder -size 1033c → search files by size (c = bytes)
- man command → the manual for any command

## Stuck on
- cs50.dev codespace not loading → submit pset0 later
- (add anything else you didn't understand)