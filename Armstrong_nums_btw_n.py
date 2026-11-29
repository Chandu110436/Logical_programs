n=int(input("Enter a num:")) #Enter a num
for i in range(0,n+1): 
    sum=0
    tostring=str(i)
    for j in tostring:
        sum += int(j)**len(tostring)
    if sum==i:
        print (sum,end=" ")
