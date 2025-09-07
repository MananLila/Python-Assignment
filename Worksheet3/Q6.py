def even_Odd(L):
    even = []
    for i in L:
        if i%2 == 0:
            even.append(i)
    return even

L = list(map(int,input("Enter the list of num: ").split()))
print(even_Odd(L))