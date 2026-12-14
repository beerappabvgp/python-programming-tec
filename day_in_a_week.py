'''

1 -> Monday 
2 -> Tuesday
3 -> Wednesday 
4 -> Thursday
....



'''


#  day as input from the user 

day = int(input("Enter day number ... "))
# if day == 1:
#     print("Monday ... ")
# elif day == 2:
#     print("Tuesday ... ")
# elif day == 3:
#     print("Wednesday ... ")
# elif day == 4:
#     print("Thursday ..... ")
# elif day == 5:
#     print("Friday ... ")
# elif day == 6:
#     print("Saturday ... ")
# elif day == 7:
#     print("sunday ... ")
# else:
#     print("Invalid day ...")

# match case 

match day:
    case 1:
        print("monday ... ")
    case 2:
        print("tuesday ... ")
    case 3:
        print("wednesday ... ")
    case 4:
        print("thursday ... ")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7:
        print("sunday")
    case default:
        print("invalid day ... ")