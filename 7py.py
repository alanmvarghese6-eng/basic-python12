x = int(input("Enter a string: "))
a = x.replace(" ", "")
if x == x[::-1]:
    print("palindrome")
else:
    print("not palindrome")


