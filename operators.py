# read the num1 from the user

num1 = input("Enter num1 .... ")
num2 = input("Enter num2 .... ")
num1 = int(num1)
num2 = int(num2) # type casting 

# print(type(num1))
# print(type(num2))
# arithemetic operators 
mul = num1 * num2
add = num1 + num2
sub = num1 - num2
div = num1 / num2
rem = num1 % num2

print("The result of arithmetic operators .... ")
print(f"The res of addition : {add}")
print(f"The res of multiplication is : {mul}")
print(f"The res of division is : {div}")
print(f"The res of rem is : {rem}")
print(f"The res of sub is : {sub}")


print(f"== operator : { num1 == num2 }")

# comparision operators 
print(f"> operator : { num1 > num2 }")
print(f"< operator : { num1 < num2 }")
print(f">= operator : { num1 >= num2 }")
print(f"<= operator : { num1 <= num2 }")

# logical operators 

'''
and operator 
or operator 
not operator 
'''

# Logical operators 

# and operators 
print("And operators .... ")
print(f"True and True : { True and True }")
print(f"True and False : {True and False}")
print(f"False and True is : {False and True}")
print(f"False and False is : { False and False }")



print("OR operators .... ")
print(f"True or True : { True or True }")
print(f"True or False : {True or False}")
print(f"False or True is : {False or True}")
print(f"False or False is : { False or False }")


# not operator 
print ("not operators ... ")
print(f"Not true : {not True}")
print(f"Not False : { not False }")

# bitwise operators 

print (20 >> 10)