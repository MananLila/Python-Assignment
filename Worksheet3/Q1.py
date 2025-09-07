def diff(a):
    if(a>17):
        return 2*(a-17)
    else:
        return 17-a
a = int(input("Enter the num: "))
print(diff(a))