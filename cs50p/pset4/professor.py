import random


def main():
    score = 0
    lev = get_level()

    for _ in range(1, 11):
        x = generate_integer(lev)  # CHANGED: passes the level
        y = generate_integer(lev)  # CHANGED
        ans = read_answer(x, y)  # CHANGED: safe input, see NEW function
        count = 0
        while True:
            if ans is not None and (x + y) == ans:
                score = score + 1
                break
            elif count == 2:  # CHANGED: 3rd wrong answer ends the problem
                print("EEE")  # NEW
                print(f"{x} + {y} = {x + y}")  # NEW: show the right answer
                break
            else:
                print("EEE")
                ans = read_answer(x, y)  # CHANGED
                count = count + 1
    print(f"YOUR SCORE IS: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0 and level <= 3:
                return level
            else:
                pass
        except ValueError:
            pass


def read_answer(x, y):  # NEW
    try:
        return int(input(f"{x} + {y} = "))
    except ValueError:
        return None


def generate_integer(level):  # CHANGED: takes the level, as the pset requires
    if level == 1:  # your if/elif moved here, with the end values fixed
        start = 0
        end = 9
    elif level == 2:
        start = 10
        end = 99
    elif level == 3:
        start = 100
        end = 999
    else:
        raise ValueError  # NEW
    x = random.randint(start, end)
    return x


if __name__ == "__main__":
    main()
