num = 8
is_prime = True

for i in range(2, int(5 ** 0.5) + 1):
    if num % i == 0:
        is_prime = False
        break

# for i in range(2, num):
#     if num % i == 0:
#         is_prime = False
#         break
    
if is_prime:
    print("The given number is a prime number .... ")
else:
    print("The given number is not a prime number ... ")