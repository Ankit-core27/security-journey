name = input("Input: ")
newname = ""
for i in name:
    if i.lower() not in "aeiou":
        newname = newname + i

print("Output:", newname)
