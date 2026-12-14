# Write a program to find whether the person is eligible to vote or not 

age = int(input("Enter your age ... "))
if (age < 0 or age > 100):
    print("invalid age ... ")

elif age >= 18:
    print("Person is eligible to vote ... ")
else:
    print("not eligible to vote ... ")
    
    
    
    
# print("first")
# print("second")
# print("third")