'''
1.  Extract Digits from a Number

Input: 4582

Output:

    2
    8
    5
    4


'''


number = 2345 # write 

while number != 0:
    digit = number % 10 # write
    print(digit) # read
    number = number // 10 # update 
