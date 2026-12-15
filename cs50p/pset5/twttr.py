def main():
    name = input("Input: ")
    print("Output:", shorten(name))


def shorten(word):
    newname = ""
    for i in word:
        if i.lower() not in "aeiou":
            newname = newname + i
    return newname


if __name__ == "__main__":
    main()
