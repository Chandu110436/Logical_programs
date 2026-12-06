# Finding Matching characters in two strings
#Method 2


str1 = input("Enter first string: ")
str2 = input("Enter second string: ")
matching = set(str1) & set(str2)

if len(matching) > 0:
    print("Matching characters:", matching)
    print("Num of Matching characters:", len(matching))
else:
    print("No matching characters are found")