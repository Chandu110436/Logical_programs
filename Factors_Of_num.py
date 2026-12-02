n=int(input("Enter a num: "))
total=[]
for i in range(1,n+1):    
    if n%i==0:
        print(i,end=" ")
        total.append(i)
print("\nNo of Factors for ",n,"is",len(total))