def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    count = 0
    c = 0
    for letter in s:
        if letter.isalpha():
            count = count + 1
            c = c + 1
        else:
            break
    for digit in s[c:]:
        if not digit.isdigit():
            return False
    if c < len(s) and s[c] == "0":
        return False
    if not 2 <= len(s) <= 6:
        return False
    if not count >= 2:
        return False
    return True


if __name__ == "__main__":
    main()
