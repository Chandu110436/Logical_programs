n=int(input("Enter a num:"))
sum = 0
a=n #assigning the original n value in to a

while n>0:
    num =n%10
    sum += num**3
    n=n//10
if a==sum:
    print(a,"Is an armstrong")
else:
    print("For",a,"the sum is:",sum)
    print("So",a,"Is not an armstrong")