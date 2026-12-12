firstName = input("Enter your first name")
newfirstname = ""
for i in firstName:
    if i.isupper() is True:
        newfirstname = newfirstname + f"_{i.lower()}"
    else:
        newfirstname = newfirstname + i
print(newfirstname)
