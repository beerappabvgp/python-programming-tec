'''

Write a program for this 

verify the password and allow the user to login to the application 
correct password is : cs is fun!!!
'''


correct_password = "cs is fun"
password = input("Enter your password")
attempts = 5
isLoggedIn = False
for i in range(attempts):
    if password == correct_password:
        isLoggedIn = True
        break
    password = input("ReEnter your password ... ")

if isLoggedIn:
    print("Login successful ...")
else:
    print("Login Unsuccessful .... ")


# num_of_iter = 0
# while correct_password != password:
#     num_of_iter += 1
#     print("Incorrect password, please enter again .... ")
#     password = input("Enter your password .... ")
# print(num_of_iter)
# print("Login successful .... ")

