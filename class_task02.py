# Practise Session : 

# 1. List – Remove Duplicate Elements
# Write a Python program to remove duplicate elements from a list without using set().

# Input:
numbers = [10, 20, 10, 30, 20, 40, 50]

new = []
for i in numbers:
    if i not in new:
        new.append(i)
print(new)        

# Expected Output:
# [10, 20, 30, 40, 50]

# 2. List – Find Second Largest Number
# Write a program to find the second-largest number from a list without using the sort() method.

# Input:
numbers = [10, 50, 30, 80, 60, 80]

largest = 0
second_largest= 0

for i in numbers:
    if i > largest :
        largest = second_largest
        largest = i
    elif i > largest and i != largest :
        second_largest = i
print("largest is :",second_largest)

# Expected Output:
# Second Largest: 60


# 3. Set – Common Elements
# Write a program to find common elements between two sets.

# Input:
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

print(set1 & set2)

# Expected Output:
# {30, 40, 50}

# 4. Set – Unique Elements
# Write a program to find elements that are present in the first set but not in the second set.

# Input:
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

print(set1 - set2)

# Expected Output:
# {1, 2}

# 5. Tuple – Find Maximum and Minimum
# Write a program to find the maximum and minimum values from a tuple without using max() and min().

# Input:
numbers = (45, 12, 78, 23, 90, 5)

max = 0
min = 0

for i in numbers:
    if i > max:
        max = min
        max = i
    elif i < max and i != max :
        min = i
print("max :", max)
print("min :", min)            

# Expected Output:
# Maximum: 90
# Minimum: 5


# 6. Dictionary – Student Marks
# Create a dictionary containing student names and their marks.

# Write a program to:
# - Display all student names and marks.

students = {    "Rahul": 75,    "Amit": 45,    "Sneha": 90,    "Priya": 65,    "Rohit": 55}

print(students.items())
s = students.values()

# - Find the student who scored the highest marks.

max = 0
for i in s:
    if i > max:
        max = i
print(max) 

# - Calculate the average marks.
total = 0
count = 0

for i in s:
    total = total + i
    count = count + 1
    avg = count / total
print(avg)     

# - Display students who scored more than 60.
# Input:

for key , values in students.items():
    if values > 60:
        print("Name : ", key, "marks :", values)

# 7. Dictionary – Character Frequency
# Write a Python program to count the frequency of each character in a given string and store the result in a dictionary.

# Input:
text = "programming"

dic = {}

for i in text:
    if i not in dic:
        dic[i] = 1
    else:
        dic[i] = dic[i] + 1
print(dic)        
    
# 8. Class & Object – Employee Management
# Create an Employee class with the following attributes:
# - Employee ID
# - Employee Name
# - Department
# - Salary
# Create a method display_details() to display employee information.

# Create at least 3 employee objects and display their details.

class Employee:
    def __init__(self,emp_id, emp_name , department, salary):
        self.id = emp_id 
        self.emp_name = emp_name
        self.department = department
        self.salary = salary
        
    def display_details(self):
        print("Name :", self.emp_name)
        print("id :", self.id)
        print("department :", self.department)
        print("salary :", self.salary)

emp1 = Employee("vaishnavi", 121, "Hr", 45000)
emp2 = Employee("rani", 122, "Software tester", 55000)
emp3 = Employee("Suraj", 123, "Senior data analyst", 85000)
            
# 9. OOP – Bank Account
# Create a BankAccount class with the following attributes:
# - Account Number
# - Account Holder Name
# - Balance
# Create the following methods:
# 1. deposit() – Add money to the account.
# 2. withdraw() – Withdraw money from the account.
# 3. check_balance() – Display current balance.
# Condition:
# - Withdrawal should not be allowed if the balance is insufficient.
# - Deposit amount must be positive.
# - Create at least 2 objects.

class BankAccount:
    def __init__(self, ac_number, ac_holder_name, balance):
        self.ac_number = ac_number
        self.ac_holder = ac_holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful")
        else:
            print("Enter a valid amount")


    def withdraw_amount(self, amount):
        if amount <= 0:
            print("Enter a valid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawal successful")

    def display(self):
        print("Account Holder:", self.ac_holder)
        print("Account Number:", self.ac_number)
        print("Final Balance:", self.balance)


account1 = BankAccount(1234314, "Vaishnavi", 4500)

account1.deposit(500)
account1.withdraw_amount(500)
account1.display()
     
# 10. OOP – Library Management System
# Create a class called Library with the following attributes:
# - Book ID
# - Book Name
# - Author Name
# - Availability Status
# Create the following methods:
# 1. add_book() – Add a new book.
# 2. display_books() – Display all books.
# 3. issue_book() – Issue a book.
# 4. return_book() – Return an issued book.
# Condition:
# - A book cannot be issued if it is already issued.
# - A book cannot be returned if it is already available.
# - Use multiple objects to manage books.

class Library:
    
    books = []
    
    def __init__(self,book_id, book_name, author_name , availability_status):
        self.book_id = book_id
        self.book_name = book_name
        self.author_name = author_name
        self.availability_status = availability_status
        
    def add_books(self):
        Library.books.append(self)
        
    def display_books(self):
        
        for i in Library.books:
            print(i.book_id)
            print(i.book_name)
            print(i.author_name)
            print(i.availability_status)
            
            
    def issue_book(self, book_id):
        
        for i in Library.books:
            if i.book_id == book_id:
                if i.availability_status == True:
                    i.availability_status = False
                    print("Book issued sucessfully..")
                else:
                    print("Book is already issued")
                    
                break
        
        else:
            print("Not found")                     
def return_book(self, book_id):
    
    for i in Library.books:
        if i.book_id == book_id:

            if i.availability_status == False:
                i.availability_status = True
                print("Book returned successfully!")

            else:
                print("Book is already available!")

            break

    else:
        print("Book not found!")

book1 = Library(11,'python','dravid',True)
book2 = Library(12,'SQL', 'nick', False)
book3 = Library(13,'Java', 'krk', True)    


    
    
            
        
        
    
    