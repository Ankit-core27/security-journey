import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    matches = re.search(
        r"^(\d{1,2})(?::(\d\d))? (AM|PM) to (\d{1,2})(?::(\d\d))? (AM|PM)$", s
    )
    if not matches:
        raise ValueError
    start = to_24h(matches.group(1), matches.group(2), matches.group(3))
    end = to_24h(matches.group(4), matches.group(5), matches.group(6))
    return f"{start} to {end}"


def to_24h(hour, minute, ampm):
    hour = int(hour)
    if minute is None:
        minute = 0
    else:
        minute = int(minute)
    if hour not in range(1, 13) or minute not in range(0, 60):
        raise ValueError
    if ampm == "PM" and hour != 12:
        hour = hour + 12
    if ampm == "AM" and hour == 12:
        hour = 0

    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
