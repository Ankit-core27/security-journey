while True:
    try:
        Fraction = input("Fraction: ")
        x, y = Fraction.split("/")  # the risky lines go here
        x = int(x)
        y = int(y)
        if x > y:
            raise ValueError
        percent = round((x * 100 / y))
    except (ValueError, ZeroDivisionError):
        pass
    else:
        if percent <= 1:
            print("E")
        elif percent >= 99:
            print("F")
        else:
            print(f"{percent}%")
        break
