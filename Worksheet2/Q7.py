import random
import string

# def gen_rand_str(num_str, min, max):
#     letters = string.ascii_letters 
#     result = []
#     for _ in range(num_str):
#         length = random.randint(min, max)
#         rand_str = ''.join(random.choice(letters) for _ in range(length))
#         result.append(rand_str)
#     return result

# random_strings = gen_rand_str(100, 6, 8)
# for s in random_strings:
#     print(s)



# def prime(n):
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#            return False
#     else:
#         return True
# def primes_bw(start, end):
#     primes = []
#     for num in range(start, end + 1):
#         if prime(num):
#             primes.append(num)
#     return primes

# print(primes_bw(600, 800))


for num in range(100, 1001):
        if num % 7 == 0 and num % 9 == 0:
            print(num)