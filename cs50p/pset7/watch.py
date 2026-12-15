import re


def main():
    print(parse(input(" HTML:")))


def parse(s):
    matches = re.search(
        r'src="https?://(?:www\.)?youtube\.com/embed/([a-z0-9_-]+)"',
        s,
        re.IGNORECASE,
    )
    if matches:
        return f"https://youtu.be/{matches.group(1)}"
    return None


if __name__ == "__main__":
    main()
