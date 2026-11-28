#program to check the string is palindrome

n=input("Enter a string:")
reverse= n[::-1] #slicing
print(reverse)
if reverse == n: #Check Entered string is equals to reversed string
    print(n,"is palindrome ")
else:
    print(n,"Not a palindrome")
