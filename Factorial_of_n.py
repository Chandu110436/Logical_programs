#To check the factorial num
#5 factorial= 1*2*3*4*5
while True:
    n=int(input("Enter a num:"))
    if n==-1: #enter -1 to stop the loop
        print("Stopped")
        break
    sum=1
    if n<0:#it checks the n is less than 0
        print("Invalid num")
    else: #if the n is greater that 0 it will comes to this 
        for i in range(1,n+1): 
            if i==n:
                print(i,end=" ")
            else:
                print(i,end="*")
            sum *=i
        print("\nFactorial of",n,"=",sum)