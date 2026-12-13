names = []
while True:

    try:
        name = input("Name: ")
        names.append(name)
    except EOFError:
        break
count = 0
print("Adieu, adieu ", end="")
for n in names:
    if len(names) == 1:
        print(f", to {n}", end="")
    else:
        if count == 0:
            print(f", to {n}", end="")
        elif count != (len(names) - 1):
            print(f", {n},", end="")
        else:
            print(f" and {n}", end="")
        count = count + 1
