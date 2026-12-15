'''

2.  Sum of Digits

Input: 4583

Output:

    20

Calculation: 4 + 5 + 8 + 3 = 20


'''

number = 4561
sum = 0

while number != 0:
    digit = number % 10
    sum += digit
    number = number // 10
    
print(sum)