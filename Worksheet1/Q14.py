num=int(input("Enter num: "))
check = 0
for i in range(2,num):
    if(num%i==0):
        check=1

if(check>0):
    print(num,"is not a prime number")
else:
    print(num,"is  a prime number")