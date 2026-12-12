grocery = {}
while True:
    try:
        add = input("enter the items: ").lower()
        if add in grocery:
            grocery[add] = grocery[add] + 1
        else:
            grocery[add] = 1
    except EOFError:
        break
for i in sorted(grocery):
    print(grocery[i], i.upper())
