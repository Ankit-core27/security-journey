def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percent = convert(fraction)
            break
        except (ValueError, ZeroDivisionError):
            pass
    print(gauge(percent))


def convert(fraction):
    x, y = fraction.split("/")
    x = int(x)
    y = int(y)
    if y == 0:
        raise ZeroDivisionError
    if x > y:
        raise ValueError
    return round(x * 100 / y)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
