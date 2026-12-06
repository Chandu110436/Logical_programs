#Program to find prime numbers from 1 to n and count them
n=int(input("enter a num:"))
total=[]
for i in range(2,n+1):
    for j in range (2,i):
        if i%j==0:
            break
    else:
        print (i,end=" ")
        total.append(i)
print("\nNo of prime nums from 1 to",n,"is",len(total))