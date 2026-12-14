'''
Write a program for the below requirements : 

lets say we are conducting e-voting 
we need to verify whether the person voting is a real person or a bot 
and then only real persons should be allowed to vote and block the bots 


example - 
isBot - True/False 
'''
# nested conditional statements 
age = int(input("Enter your age: "))
is_bot = True
if(not is_bot):
    if (age < 0 or age > 100):
        print("invalid age ... ")
    elif (age >= 18):
        print("eligible to vote ... ")
    else:
        print("not eligible to vote ... ")
else:
    print("Bots are not allowed to vote ..... ")

