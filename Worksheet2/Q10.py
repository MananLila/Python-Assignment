def check(num):
    is_even = (num % 2 == 0)  # Boolean variable to check evenness
    if is_even:
        return f"{num} is even."
    else:
        return f"{num} is odd."


num = int(input("Enter num: "))
print(check(num))