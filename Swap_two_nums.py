#Swap two nums without temporary variable
a=int (input("Enter First num:"))
b=int (input("Enter Second num:"))
print("Before swapping: a=",a,"b=",b)
print("Method 1: Using arithmetic operations")
a=a+b
b=a-b
a=a-b
print("After swapping: a=",a,"b=",b)

print("Method 2: Using a single line of code")
a,b=b,a
print("After swapping: a=",a,"b=",b)


print("Method 3: Using a list")
a=[a,b]
b=a[0]
a=a[1]
print("After swapping: a=",a,"b=",b)


print("Method 4: Using a function")
def swap(x,y):
    return y,x
a,b=swap(a,b)
print("After swapping: a=",a,"b=",b)


print("Method 5: Using temp")
c=a
a=b
b=c
print("After swapping: a=",a,"b=",b)