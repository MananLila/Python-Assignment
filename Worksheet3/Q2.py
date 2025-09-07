def test_range(n):
    if(n>=100 and n<=1000):
        print("Num is bw 100 and 1000")
    elif(n>=100 and n<=2000):
        print("Num is bw 100 and 2000")
    else:
        print("Num is not bw 100 and 2000")

n = int(input("Enter the num: "))
test_range(n)