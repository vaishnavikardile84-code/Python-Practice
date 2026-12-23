# ## SECTION 1: EXCEPTION HANDLING

# 1. Accept product price and quantity, calculate the total amount, and handle ValueError for invalid input.
# Product Billing System
try : 
    price = int(input("Enter a price:"))
    quantity = int(input("Enter a quantity:"))
    
    total_amount = 0
    
    if price < 0 or quantity < 0:

        
        print("Enter a valid value")
    else :
        print("total amount :", price * quantity)
      
except ValueError :
    print("Please do not enter string value")
    
finally:
    print("Thank you")   
 
# 3. Accept two numbers and perform division while handling ValueError 
# and ZeroDivisionError separately.

try :
    num1 = int(input("Enter a num :"))
    num2 = int(input("Enter a num :"))
        
    div = num1 / num2  
              
    print(div)  
          
except ValueError : 
    print("Enter numbers only")
    
except ZeroDivisionError :
    print("do not enter zero")

#ccept a list index from the user, display the corresponding element, 
# and handle IndexError.

li = [12,45,78,97,4]

try : 
    i = int(input("Enter a index :"))
    
    idx = li[i]
    print(idx)  
          
except IndexError :
    print("Enter a valid index")
    
# 5. Create a function that validates employee salary and 
# raises ValueError if the salary is zero or negative.

try :
    
    salary = 12
    
    def emp_salary():
        if salary > 0 :
            print(salary)
        else:
            raise ValueError("Salary must be greater than zero")
            
    emp_salary()        
            
except ValueError as e :
    print(e)

# # 6. Create a withdrawal program that raises a custom
# InsufficientBalanceError when the withdrawal amount exceeds the balance.



class InsufficientBalanceError(Exception):
    pass

try:
    
    balance = 560
    withdraw = int(input("Enter a amount:"))

    if withdraw > balance:
        
        raise InsufficientBalanceError("Withdrawal amount is greter than balance")
    else:
        final_amt = balance - withdraw
        print(final_amt)
        
except InsufficientBalanceError :
    print("Enter sufficient salary")

# 7. Create a login system that handles multiple exceptions for invalid 
# username and password inputs.

class InvalidCredentials(Exception):
    pass

class InvalidPass(Exception):
    pass 

class InvalidUsername(Exception):
    pass

try : 
    username = input("Enter user name")
    password = input("Enter password")
   
    user = 'vaish'
    passw = '1234'
    
    if password == passw :
        print(password)
    else:
        raise InvalidPass("Invalid Password")
    
    if username == user :
        print(username)
    else:
        raise InvalidUsername("Invalid Username")
    
except InvalidPass as  b :
    print(b)
    
except InvalidUsername as c :
    print(c)       
 
# 8. Create a Student class that validates marks between 0 and 100 using
# exception handling.

class InvalidMarksException(Exception):
    pass

try :
    
    marks = int(input("Enter a marks :"))
    
    class Student:
        def __init__(self, marks):
            self.marks = marks
        
            if marks <= 100 and marks >= 0:
                print("Marks :", marks)
            else:
                raise InvalidMarksException("Enter a valid marks")
    stud1 = Student(marks)
    
except InvalidMarksException as a:
    print(a)

# # 9. Create a program that reads user input, validates its data type,
# and handles multiple possible exceptions.



try :
    
        age = int(input("Enter a age: ")) 
           
        if type(age) == int:
            print(age)
        else:
                raise ValueError("Enter a valid interger value")
    
        if age > 0:
            print("Age :", age)
        else:
            raise ValueError("Do not enter -ve age")
    
    
except ValueError as e :
    print(e)
    
finally : 
    print("Program Executed")    

# # 10. Build an online shopping checkout system using multiple exceptions and
# custom exceptions.

    class InsufficientStockException(Exception):
        pass    
try :
        product_name = input("Enter a product name : ") 
        quantity = int(input("Enter a quantity: "))
        
        name = "laptop"
        price = 50000
        stockk = 9
       
        if name == product_name:
            print("Product selected :", name)
            print("Price of selected product is:", price)
        else:
            raise ValueError("Enter a available product")
        
        if stockk >= quantity :
                print("Quantity of the selected product : ",quantity)
                print("Total amount:", price * quantity)
            
        else :
                raise InsufficientStockException("Insufficient stock")
                
except ValueError as q:
    print("input error :",q)
    
except InsufficientStockException as s:
    print(" input error :",s)      
    
# # ## SECTION 2: FILE HANDLING

# 11. Create a text file and write student name, age, and course into it.
with open("handlingDemo.py", 'x') as file:
    file.write("Name : Vaish\n")
    file.write("Age : 22\n")
    file.write("Course : MCA\n")
    
# # 12. Read and display the complete contents of an existing text file.

with open("handlingDemo.py", "r") as file:
        print(file.read())

# # # 13. Accept new employee details and append them to an existing employee file.
file = open("handlingDemo.py", "a")
file.write(" Name : vaish")

file.close()
    
# # 14. Demonstrate read, write, append, and exclusive creation file modes.

with open("new.py","x") as file:
    file.write("New data")

with open("new.py", "a") as file:
    file.write("Ham pagal hai")
    
with open("new.py", ) as  file:   
    print(file.read())
    
# # 15. Read a file line by line and count the total number of lines, words, and characters.

with open ("new.py", "w") as file:
    file.write("name : Vaishnavi\n")
    file.write("age : 21\n")
    file.write("collage : mca\n")
    file.write("Department : Python Developer\n")
    
with open ("new.py", "r") as file:
    
    total_lines = 0
    total_words = 0
    total_character = 0
    
    for i in file:
        
        total_lines = total_lines + 1
        total_words += len(i.split())   
        total_character += len(i)
             

    print("Total Lines:", total_lines)
    print("Total Words:", total_words)
 #   print("Total Characters:", total_character)

#     # SECTION 2: FILE HANDLING

# #     "16. Create a file and write five employee records into it using a loop.",

with open("file_py.py", 'x') as file:
    file.write("Vaish\n") 
    file.write("Suraj\n")
    file.write("Bhagyashree")
    file.write("kamal\n")
    file.write("nayan\n")
    file.write("Python\n")
      
#     "17. Read a file and count how many times a particular word appears.",

with open("syestes.py", "r") as f:
    data = f.read()
    count = 0
    for i in data.split() :
        if i == "Dost":
            count = count + 1
    print("suraj appers ", count," times")    
