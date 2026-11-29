n=int(input("Enter a num:")) #insert a num
sum = 0
tostring = str(n)
for i in tostring:
    sum += int(i)**len(tostring)
if sum == n:
    print(n,"Is an armstrong")
else:
    print("For",n,"the sum is:",sum)
    print("So",n,"Is not an armstrong")
