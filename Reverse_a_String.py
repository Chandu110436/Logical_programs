#program to Reverse a string 
n=input("Enter a string:")
print (n[::-1]) # slicing 

print("Reverse a string without slicing")
print(n)
reverse=" "
for i in n:
    reverse = i+reverse
print(reverse)
#Time complexity is O(n).
