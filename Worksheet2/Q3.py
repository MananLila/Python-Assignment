def mul(L):
    total=1
    for num in L:
        total*=num
    return total

L = [1,2,3,4,5]
print("Product: ",mul(L))