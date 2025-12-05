x = int(input("enter a number:"))
sum = 0
for i in range(1,(x//2)+1):
          if x%i==0:
            sum=sum+i

if sum == x:
    print( " Perfect Number")
else:
     print( "NOT a Perfect Number")