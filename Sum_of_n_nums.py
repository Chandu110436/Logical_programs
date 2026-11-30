#Sum  of numbers from 1 to n
n=int(input("Enter n value:"))#enter the num
sum=0 #assign 0 to sum 
for i in range (1,n+1): #check the range from 1 to n+1 
        print(i,end=" ") #'end=""'= to print '1 2 3 4 5 etc'
        sum +=i #here sum = sum +i 
print("\nSum=",sum) #print sum 

#Time complexity is O(n).

