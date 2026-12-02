#Armstrong using int converting to string
n=int(input("Enter a num:")) #insert a number 
sum = 0 #assign sum is 0
tostring = str(n) #converting intiger into string  
for i in tostring: #check if i is in tostring
    sum += int(i)**len(tostring)  #Now string is converting to int and checks the length of tostring to add that into the power of int and assign this all into sum
if sum == n: #checks the sum is equal to n 
    print(n,"Is an armstrong") #print the n
else: #if the sum is not equal to n
    print("For",n,"the sum is:",sum) #print the n and sum 
    print("So",n,"Is not an armstrong") #print it is not an armsrrong

#Time cmplexity is O(log n)
#Output
'''EX_1: 
Enter a num : 153
153 is Armstrong'''
