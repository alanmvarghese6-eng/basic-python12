x = input("enter a string:")
for i in x:
    if i.islower():
        print(i.upper(),end="")
    else:
        print(i.lower(),end="")
