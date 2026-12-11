import sys

# check for errors
if len(sys.argv) < 2:
    sys.exit("too few arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many arguments")

# print name tags
print("hello,my name is", sys.argv[1])

# for printing multiple arguments
for arg in sys.argv:
    print("hello,my name is", arg)
# it will contain a problem of coming the program name at first
for arg in sys.argv[1:]:
    print("hello,my name is", arg)
