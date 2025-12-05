a, b = 0, 1
n = int(input("Enter the n: "))
# print(a,b,end=' ')
for i in range(n-1):
    a, b = b, a+b
print(b,end=' ')
