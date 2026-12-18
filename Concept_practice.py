# # # ## SECTION 1: EXCEPTION HANDLING

# # # 1. Accept product price and quantity, calculate the total amount, and handle ValueError for invalid input.
# # # Product Billing System
# # try : 
# #     price = int(input("Enter a price:"))
# #     quantity = int(input("Enter a quantity:"))
    
# #     total_amount = 0
    
# #     if price < 0 or quantity < 0:

        
# #         print("Enter a valid value")
# #     else :
# #         print("total amount :", price * quantity)
      
# # except ValueError :
# #     print("Please do not enter string value")
    
# # finally:
# #     print("Thank you")   
 
# # # 3. Accept two numbers and perform division while handling ValueError 
# # # and ZeroDivisionError separately.

# # try :
# #     # num1 = int(input("Enter a num :"))
# #     # num2 = int(input("Enter a num :"))
        
# #     # div = num1 / num2  
              
# #     # print(div)  
          
# # except ValueError : 
# #     print("Enter numbers only")
    
# # except ZeroDivisionError :
# #     print("do not enter zero")

# ##ccept a list index from the user, display the corresponding element, 
# # and handle IndexError.

# # li = [12,45,78,97,4]

# # try : 
# #     i = int(input("Enter a index :"))
    
# #     idx = li[i]
# #     print(idx)  
          
# # except IndexError :
# #     print("Enter a valid index")
    
# # # 5. Create a function that validates employee salary and 
# # raises ValueError if the salary is zero or negative.

# try :
    
#     salary = 12
    
#     def emp_salary():
#         if salary > 0 :
#             print(salary)
#         else:
#             raise ValueError("Salary must be greater than zero")
            
#     emp_salary()        
            
# except ValueError as e :
#     print(e)

# # # 6. Create a withdrawal program that raises a custom
# # InsufficientBalanceError when the withdrawal amount exceeds the balance.



# # class InsufficientBalanceError(Exception):
# #     pass

# # try:
    
# #     balance = 560
# #     withdraw = int(input("Enter a amount:"))

# #     if withdraw > balance:
        
# #         raise InsufficientBalanceError("Withdrawal amount is greter than balance")
# #     else:
# #         final_amt = balance - withdraw
# #         print(final_amt)
        
# # except InsufficientBalanceError :
# #     print("Enter sufficient salary")

# # # 7. Create a login system that handles multiple exceptions for invalid 
# # username and password inputs.

# # class InvalidCredentials(Exception):
# #     pass

# # class InvalidPass(Exception):
# #     pass 

# # class InvalidUsername(Exception):
# #     pass

# # try : 
# #     username = input("Enter user name")
# #     password = input("Enter password")
   
# #     user = 'vaish'
# #     passw = '1234'
    
# #     if password == passw :
# #         print(password)
# #     else:
# #         raise InvalidPass("Invalid Password")
    
# #     if username == user :
# #         print(username)
# #     else:
# #         raise InvalidUsername("Invalid Username")
    
# # except InvalidPass as  b :
# #     print(b)
    
# # except InvalidUsername as c :
# #     print(c)       
 
# # # 8. Create a Student class that validates marks between 0 and 100 using
# # exception handling.

# # class InvalidMarksException(Exception):
# #     pass

# # try :
    
# #     marks = int(input("Enter a marks :"))
    
# #     class Student:
# #         def __init__(self, marks):
# #             self.marks = marks
        
# #             if marks <= 100 and marks >= 0:
# #                 print("Marks :", marks)
# #             else:
# #                 raise InvalidMarksException("Enter a valid marks")
# #     stud1 = Student(marks)
    
# # except InvalidMarksException as a:
# #     print(a)

# # # 9. Create a program that reads user input, validates its data type,
# # and handles multiple possible exceptions.



# try :
    
#         age = int(input("Enter a age: ")) 
           
#         if type(age) == int:
#             print(age)
#         else:
#                 raise ValueError("Enter a valid interger value")
    
#         if age > 0:
#             print("Age :", age)
#         else:
#             raise ValueError("Do not enter -ve age")
    
    
# except ValueError as e :
#     print(e)
    
# finally : 
#     print("Program Executed")    

# # # 10. Build an online shopping checkout system using multiple exceptions and
# # custom exceptions.

#     class InsufficientStockException(Exception):
#         pass    
# try :
#         product_name = input("Enter a product name : ") 
#         quantity = int(input("Enter a quantity: "))
        
#         name = "laptop"
#         price = 50000
#         stockk = 9
       
#         if name == product_name:
#             print("Product selected :", name)
#             print("Price of selected product is:", price)
#         else:
#             raise ValueError("Enter a available product")
        
#         if stockk >= quantity :
#                 print("Quantity of the selected product : ",quantity)
#                 print("Total amount:", price * quantity)
            
#         else :
#                 raise InsufficientStockException("Insufficient stock")
                
# except ValueError as q:
#     print("input error :",q)
    
# except InsufficientStockException as s:
#     print(" input error :",s)      
    
# # # ## SECTION 2: FILE HANDLING

# # # 11. Create a text file and write student name, age, and course into it.
# with open("handlingDemo.py", 'x') as file:
    # file.write("Name : Vaish\n")
    # file.write("Age : 22\n")
    # file.write("Course : MCA\n")
    
# # # 12. Read and display the complete contents of an existing text file.

# with open("handlingDemo.py", "r") as file:
#         print(file.read())

# # # # 13. Accept new employee details and append them to an existing employee file.
# file = open("handlingDemo.py", "a")
# file.write(" Name : vaish")

# file.close()
    
# # # 14. Demonstrate read, write, append, and exclusive creation file modes.

# with open("new.py","x") as file:
#     file.write("New data")

# with open("new.py", "a") as file:
#     file.write("Ham pagal hai")
    
# with open("new.py", ) as  file:   
#     print(file.read())
    
# # # 15. Read a file line by line and count the total number of lines, words, and characters.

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
    print("Total Characters:", total_character)
                
# # # 16. Read numbers from a file and calculate their sum and average.



# # # 17. Handle FileNotFoundError and PermissionError while reading a file.
# # # 18. Use the with statement to read and write files and understand automatic file closing.
# # # 19. Create a CSV file containing employee details and display employees whose salary is above 30000 using the csv module.
# # # 20. Build a Student Record Management System that supports adding, viewing, searching, and updating records stored in a file.

# # # ## SECTION 3: MULTITHREADING

# # # 21. Create two threads that execute two different functions using the threading module.
# # # 22. Create three threads and demonstrate the use of start() and join().
# # # 23. Pass different arguments to multiple threads using the args parameter.
# # # 24. Create a custom thread class by inheriting from threading.Thread and overriding the run() method.
# # # 25. Display thread names, thread identifiers, and their execution status.
# # # 26. Create a daemon thread and demonstrate how its execution differs from a normal thread.
# # # 27. Create multiple threads that update a shared counter and observe a possible race condition.
# # # 28. Use threading.Lock() to protect a shared variable from simultaneous modifications.
# # # 29. Create a program that processes multiple files concurrently using threads.
# # # 30. Build a multithreaded task-processing application using threads, synchronization, and proper thread management.


# # # ## SECTION 4: MODULES AND PACKAGES

# # # 31. Create a custom module containing arithmetic functions and import it into another Python file.
# # # 32. Demonstrate import module, from module import function, and import module as alias.
# # # 33. Use the math, random, and datetime built-in modules to perform practical operations.
# # # 34. Create a module containing variables, functions, and classes, then access them from another file.
# # # 35. Demonstrate the use of if __name__ == "__main__" in a Python module.
# # # 36. Create an application using three separate modules for employee details, salary calculation, and reporting.
# # # 37. Create a Python package containing multiple modules and import functions from those modules.
# # # 38. Create a package containing subpackages and demonstrate importing modules from nested packages.
# # # 39. Demonstrate and handle ModuleNotFoundError and ImportError in a modular application.
# # # 40. Build a modular Employee Management System using separate modules for employee details, salary calculations, file storage, and exception handling.