x, y, z = input("enter the expression").split(" ")
x = int(x)


z = int(z)

if y == "+":
    print(f"{x + z:.1f}")
elif y == "-":
    print(f"{x - z:.1f}")
elif y == "*":
    print(f"{x * z:.1f}")
elif y == "/":
    if z != 0:
        print(f"{x / z:.1f}")
    else:
        print("/by 0 is not possible")
