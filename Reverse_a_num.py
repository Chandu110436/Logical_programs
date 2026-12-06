n = int(input("Enter a num: "))
a = n
rev = 0
count = 0
while n > 0:
    num = n % 10
    rev = rev * 10 + num
    n = n // 10
    count += 1
print("Reverse of num: ", end="")
for i in range(count):
    if i < count - len(str(rev)):
        print(0, end="")
print(rev)
