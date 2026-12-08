# TryHackMe — Offensive Security Intro
Path: Pre Security → Introduction to Cyber Security | Status: ✅ Completed

## Topic
Thinking like an attacker: finding weaknesses in a website before real hackers do (legally, in a lab).

## What I learned
- **Offensive security** = simulating a hacker's actions to find weaknesses. **Defensive security** = protecting and detecting.
- Websites often have **hidden pages** that aren't linked anywhere but are still reachable.
- **Directory brute-forcing:** a tool tries thousands of common page names to discover hidden URLs.
- A hidden **admin page with no login check** is a serious flaw (broken access control). Anyone who finds it can use it.

## Tools / commands
- `dirb http://fakebank.thm` → scans a site for hidden directories and pages. Lines starting with `+` are found pages.

## What happened in the lab
1. Target: FakeBank, a fake banking web app.
2. Ran `dirb` and found two hidden URLs, one of them an admin transfer page.
3. Opened the hidden page and deposited money into my own account. No authentication stopped me.

## How it applies in real life
- Attackers scan for forgotten admin, backup and test pages.
- **Defence:** remove unused pages, put authentication on every admin route, and monitor for scanning activity.

## In my own words
all was okay till now