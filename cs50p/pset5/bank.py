def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")


def value(greeting):
    greeting = greeting.strip().lower()
    if greeting.startswith("hello"):
        amt = 0
    elif greeting.startswith("h"):
        amt = 20
    else:
        amt = 100

    return amt


if __name__ == "__main__":
    main()
