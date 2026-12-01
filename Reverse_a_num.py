#Program to Reverse a num
print("Reverse a num in method 1")
n=int(input("Enter a num:")) #insert a number
a=n 
reverse= str(n)[::-1] #reverse the string
print(reverse) #print the reverse string

#Without using conversion from int to str 
print("Method 2")
rev=0
while (n>0):
    num =n%10
    rev=rev*10+num
    n=n//10
print("Reverse of num: {}is: {}".format(a,rev))