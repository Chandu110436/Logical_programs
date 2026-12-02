#Similar character in a string
n=input("Enter a String:")
total=set()
for i in n:
    count=n.count(i)
    if count>1:
        total.add(i)
print(total)