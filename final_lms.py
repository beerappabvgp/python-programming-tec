import json
from pathlib import Path
# We need to create student class 
from datetime import date, timedelta


book_id = 1
user_id = 1
logged_in_user_id = None
isLoggedIn = False


class Student:
    def __init__(self, username, age, roll_number, password, email, contact, department, role, user_id):
        self.username = username
        self.age = age
        self.roll_number = roll_number
        self.password = password
        self.email = email
        self.user_id = user_id
        self.role = role
        self.contact = contact
        self.department = department
        
class Book:
    def __init__(self, title, author, total_copies, price, published_year, domain, book_id, number_of_pages, available_copies):
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.price = price
        self.published_year = published_year
        self.domain = domain
        self.book_id = book_id
        self.number_of_pages = number_of_pages
        self.available_copies = available_copies
        
class BorrowedBook:
    def __init__(self, book_id, user_id, borrowed_date, return_date, status):
        self.book_id = book_id
        self.user_id = user_id
        self.borrowed_date = borrowed_date
        self.return_date = return_date
        self.status = status
        
        
def display_menu():  
    print("Welcome to the Library Management System ..... ")  
    print("1. Register") 
    print("2. Login")
    print("3. Add a book")
    print("4. Display all books")
    print("5: Borrow Book")
    print("9. Exit")
    
# creates a json file 
def create_file(filename):
    try:
        with open(filename, 'w') as f:
            json.dump([], f) # write the data into the file as an empty list 
    except Exception as e:
        print("Error occured while creating the file : ", e)
        
def store_user_data(user):
    try:
        with open("users.json", 'r') as f:
            data = json.load(f) # read the data from the file 
        for user in data:
            if user['email'] == user.email:
                print("User already exists")
                return
        # append the new data to the existing data 
        data.append(user.__dict__)
        with open("users.json", 'w') as f_w:
            json.dump(data, f_w, indent=4)
    except Exception as e:
        print("Error occured whlile storing the user data: ", e)
        

def store_book(book):
    try:
        with open("books.json", "r") as f:
            # read the book data
            data = json.load(f)
        data.append(book.__dict__)
        with open("books.json", "w") as f_w:
            # write the book data to a file 
            json.dump(data, f_w, indent = 4)
    except Exception as e:
        print("Error while storing book to a file", e)


# collect all information and store it in json file
def register():
    # username, age, roll_number, password, email, contact, department, role, user_id
    
    try:
        username = input("Enter your username : ")
        age = int(input("Enter your age: "))
        roll_number = input("Enter your roll_number")
        password = input("Enter your password : ")
        contact = input("Enter your contact number : ")
        department = input("Enter your department : ")
        email = input("Enter your email : ")
        
        with open("users.json", "r") as f:
            data = json.load(f)
        user_id = len(data) + 1
        
        student = Student(username, age, roll_number, password, email, contact, department, "student", user_id)
        # create the json file to store the students data 
        file_path = Path("users.json")
        if not file_path.is_file():
            create_file("users.json")
        # store the student data in the json file 
        store_user_data(student)
        print("User registered successfully .... ")
    except Exception as e:
        print("Error occurred while registering the user: ", e)
        
def validate_credentials(email, password):
    try:
        # read the data from the file 
        with open("users.json", "r") as f:
            data = json.load(f)
        # [{}, {}, {}, {}]
        for user in data:
            if user["email"] == email:
                # password
                if user["password"] != password:
                    print("Invalid credentials .... ") 
                    return
                else:
                    print("Login successful ... ")
                    global isLoggedIn
                    global logged_in_user_id
                    isLoggedIn = True
                    logged_in_user_id = user["user_id"]
                    return 
        print("Please register first and then Login!!!")
                
    except Exception as e:
        print("error while validating the password and email address")

def login():
    # email and password from the user 
    try:
        email = input("Enter your email: ")
        password = input("Enter your password")
        validate_credentials(email, password)
    except Exception as e:
        print("error inside login functionality", e)
    

def add_book():
    # title, author, total_copies, price, published_year, domain, book_id, number_of_pages, available_copies
    title = input("Enter the title : ")
    author = input("Enter the author : ")
    total_copies = int(input("Enter total_copies available : "))
    price = float(input("Enter price of book: "))
    number_of_pages = int(input("Enter number of pages : "))
    available_copies = int(input("Enter available copies : "))
    published_year = input("Enter published year .... ")
    domain = input("enter domain ... ")
    # create file 
    file_path = Path("books.json")
    if not file_path.is_file():
        create_file("books.json")

    # get the total number of books in the file 
    with open("books.json", "r") as f:
        data = json.load(f)
    book_id = len(data) + 1
        
    
    book = Book(title, author, total_copies, price, published_year, domain, book_id, number_of_pages, available_copies)
    
    store_book(book)
    print("Book Added successfully ... ")

def display_books():
    # read the info from the file 
    with open("books.json", "r") as f:
        data = json.load(f)
    
    # [{}, {}, {}]
    for book in data:
        print_book(book)
        
def print_book(book):
    print("=============  Book Info ====================")
    print(f"book_id: {book["book_id"]}  title: {book["title"]} author: {book["author"]} ")
    
def borrow_book():
    try:
        file_path = Path("borrowed.json")
        if not file_path.is_file():
            create_file("borrowed.json")
        print(f"isLOggedIN: {isLoggedIn}")
        if not isLoggedIn:
            print("Login first to borrow books ... ")
        
        display_books()
        book_id = int(input("enter the book_id : "))
        borrowed_books = 0
        with open("borrowed.json", "r") as b_f:
            data = json.load(b_f)
        for book in data:
            if book["user_id"] == logged_in_user_id:
                borrowed_books += 1
        if borrowed_books >= 3:
            print("Max you can borrow is only 3 books")
            return
        with open("books.json", "r") as f:
            book_data = json.load(f)
        for book in book_data:
            if book_id == book["book_id"]:
                if book["available_copies"] > 0:
                    book["available_copies"] -= 1
                    store_borrowed_book(book_id)
                    print("Borrowed book successfully ... ")
                else:
                    print("The book is not available ... ")
                    return
        print("end ... ")
    except Exception as e:
        print("exception in borrowing book ... ", e)
            
    
def store_borrowed_book(book_id):
    # book_id, user_id, borrowed_date, return_date, status
    
    today = date.today()
    current_date = date.today()
    return_date = current_date + timedelta(days=14)
    borrowed_book = BorrowedBook(book_id, logged_in_user_id, today.isoformat(), return_date.isoformat(), "borrowed")
    
    # read the book 
    with open("borrowed.json", "r") as f:
        data = json.load(f)
    
    data.append(borrowed_book.__dict__)
    print(f"data = {data}")
    with open("borrowed.json", "w") as f_w:
        json.dump(data, f_w, indent=4)

def select_option():
    option = int(input("Please select an option above : "))
    if option == 1:
        register()
    elif option == 2:
        login()
    elif option == 3:
        add_book()
    elif option == 4:
        display_books()
    elif option == 5:
        borrow_book()
    elif option == 9:
        print("Exiting the program .... ")
        exit()
        
    else:
        print("Invalid option")
        
def main():
    while True:
        display_menu()
        select_option()
    
main()
