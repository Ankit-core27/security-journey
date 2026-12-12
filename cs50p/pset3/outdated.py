months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]
while True:

    try:
        Date = input("Date: ")
        if "/" in Date:
            x, y, z = Date.split("/")
            x = int(x)
            y = int(y)
            z = int(z)
        else:
            name, y, z = Date.replace(",", "").split(" ")
            x = months.index(name) + 1
            y = int(y)
            z = int(z)

        if x in range(1, 13) and y in range(1, 32):
            print(f"{z}-{x:02}-{y:02}")
            break

    except ValueError:
        pass
