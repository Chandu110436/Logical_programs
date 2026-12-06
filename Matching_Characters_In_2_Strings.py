# Finding Matching characters in two strings
#Method 1

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

count = 0

print("Matching characters:")

for i in str1:
    for j in str2:
        if i == j:
            print(i, end=" ")
            count += 1
            break
else:
    print("No matching elements are found")

print("\nNumber of matching characters:", count)



