#Sum  of n even numbers from 1 to n
n=int(input("Enter n value:"))
sum=0
for i in range (1,n+1):
    if i%2==0:
        print(i,end=" ")
        sum +=i
print("\nSum=",sum)

#Time complexity is O(n).