#Fibonacci Sequence from 0 to n
n =int(input("Enter a num: "))#Take num from user
n1=0 #consider n1 is 0
n2=1 #consider n2 is 1
count =0 #consider count is 0
if(n<=0): #if n is less than are equal to 0  
    print("Enter a valid num") #print this
elif(n==1): #Elif n is equals to 1
    print("Fibonacci Series os 1 is 0") #print This
else: #else the both are not 
    while(count<=n): #Check the count is less than n 
        print(n1,end=" ") 
        nextElement=n1+n2 
        n1=n2
        n2=nextElement
        count=count+1


        #Loop Run like this
        '''n1=0,1,1,2,3,5,8,13,21,34,55
        n2=1,1,2,3,5,8,13,21,34,55,89
        ne=1,1,2,3,5,8,13,21,34,55,89
        count=0,1,2,3,4,5,6,7,8,9,10
        print=0,1,1,2,3,5,8,13,21,34
        '''

        '''print n1 That is first 0 than n1 is equal to n2 so it print 1 
         than n2 is equal to nextElement that is n1+n2 that is 0+1 is equal to 1
         than print 1 
         than now n1 is 1 and n2 is 1 now nextElement is n1+n2 that is 1+1 =2
         then print 2
         now n1 is 1 and n2 is 2 now nextElement is n1+n2 is 1+2 is 3''' 