# # ==========================================
# # SECTION 1: FILE HANDLING (Q1–Q5)
# # ==========================================

# # 1. Create a file named student.txt and write your name, age, course, and college name into it.

# # with open("student.txt", "w") as file:
# #     file.write("name = vaish\n")
# #     file.write("age = 21\n")
# #     file.write("course = MCA\n")
# #     file.write("collage = Adsul\n")
    
# # 2. Open the existing student.txt file and display its complete content.

# file = open("student.txt", "r")
# data = file.read()
# print(data)
# file.close()

# # 3. Accept employee details (name, ID, and department) from
# # the user and append them to an existing employee.txt file.
# # file = open("employees.txt", "a")

# # name = input("Enter name :")
# # ID = int(input("Enter ID :"))
# # ID = str(ID)
# # Dpt = input("Department name :")

# # file.write("Name" + name + "\n")
# # file.write("Id" + ID + "\n")
# # file.write(" Department" + Dpt + "\n")

# # 4. Read a file line by line and count the total number of lines, 
# # words, and characters.

# with open("employees.txt", "r") as file:

#     total_lines = 0
#     total_char = 0
#     total_words = 0

#     for line in file:
#         total_lines += 1
#         total_words += len(line.split())
#         total_char += len(line)
    
# print("lines", total_lines)
# print("words", total_words)
# print("char", total_char)    

# # 5. Accept a name from the user and search for it in a text file. 
# # Display whether the name exists or not. Handle FileNotFoundError.

# try : 

#     with open("employees.txt", "r") as file:
#         data = file.read()
#         name = input("Enter a name :")
   

#     if name in data:
#             print("Exits")
#     else:
#         print("Not exist")  
        
# except FileNotFoundError:
#     print("File could not found")
    
# finally :
#         print("Done")
# ==========================================
# SECTION 2: MODULES (Q6–Q12)
# ==========================================

# 6. Create a module named calculator.py containing functions for
# addition, subtraction, multiplication, and division. Import and 
# use these functions in another Python file.
import calaculator

calaculator.add(2,4)
print(calaculator.add(2,4))

# 7. Create a module named student.py containing student details. Import it into another file and display the details.
import student
print(student.student_details("vaish",21,98))

# 8. Import the math module and perform square root, factorial, power, and value of pi operations.

from math import sqrt , factorial , pow, pi

def calculation(num):

    print(sqrt(num))
    print(factorial(num))
    print(pow(num, 2))
    print(pi)
    
calculation(5)        

# 9. Demonstrate the difference between import module and from module 
# import function with practical examples.

import keyword

def keyss():
    print(keyword.kwlist)
keyss() 
   
from calaculator import add

def addition():
    print(add(2,4))
addition()    

# 10. Create a module named marks.py containing functions to calculate
# total marks, average marks, and percentage. Import and use these
# functions in another file.

import marks 

def cal1():
    print(marks.total(3,4))
cal1()

def cal2():
    print(marks.percentage(4,8))
cal2()

def cal3():
    print(marks.avg(7,2))
cal3()        

# 11. Import the math module using an alias and calculate the square
# root and factorial of a number.

import math as M

def calc(a):
    print(M.sqrt(a))
calc(5)

def cal9(b):
    print(M.factorial(b))
cal9(5)

     



# 12. Create a Python program using if __name__ == "__main__" and demonstrate what happens when the file is imported into another file.


# ==========================================
# SECTION 3: PACKAGES (Q13–Q19)
# ==========================================

# 13. Create a package named BankPackage containing a module named account.py. Add a function to display account details.

# 14. Import the account.py module from BankPackage into main.py and call its function.

# 15. Inside BankPackage, create functions for depositing money, withdrawing money, and checking account balance. Use these functions from main.py.

# 16. Create an EmployeePackage containing two modules: employee_details.py and employee_salary.py. Import both modules into main.py.

# 17. Create a CalculatorPackage containing separate modules for addition, subtraction, and multiplication. Import and execute all operations.

# 18. Create an __init__.py file inside a package and demonstrate importing modules from that package.

# 19. Create a StudentManagement package containing registration.py, display.py, and marks.py. Create a main program to register students, store their marks, and display their details.


# ==========================================
# SECTION 4: MULTITHREADING (Q20–Q27)
# ==========================================

# 20. Create two threads that print numbers from 1 to 5 independently.

# import threading 

# def thred1():

#     for i in range(1,6):
#         print(i)
        
# def thread2():
#     for i in range(1,6):
#         print(i)

# t1 = threading.Thread(target=thred1)
# t2 = threading.Thread(target=thread2)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Ended")                    

# # 21. Create two threads: the first prints even numbers from 1 to 20, and the second prints odd numbers from 1 to 20.

# import threading 

# def thred1():

#     for j in range(21):
#         if j % 2 == 0:
#             print(j)
        
# def thread2():
#     for i in range(21):
#         if i % 2 != 0:
#             print(i)

# t1 = threading.Thread(target=thred1)
# t2 = threading.Thread(target=thread2)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Ended Execution") 

# # 22. Create two threads: one prints your name five times and another prints your course five times.
# # import threading

# def thread1():
    
#     for i in range(1,6):
#         print("vaishnavi")
    
# def thread2():
#     for j in range(6):
#         print("Python")
        
# t1 = threading.Thread(target=thread1)
# t2 = threading.Thread(target=thread2)

# t1.start()
# t2.start()
 
# t1.join() 
# t2.join() 

# print("Done")     
            
# # 23. Create a thread using the Thread class and execute it using the start() method.

# import threading

# def task1():
#         print(" nothing")
        
# t1 = threading.Thread(target=task1) 
# t1.start()
# t1.join()

# print("Executed")       
        
# # 24. Create two threads and demonstrate the difference between start()
# # and join().

# import threading

# def thre1():
    
#     print("vaishu")
    
# def thre2():
#     print("kardile")    
    
# t1 = threading.Thread(target=thre1)
# t2 = threading.Thread(target=thre2)

# t1.start()
# t2.start()    

# t1.join()
# t2.join()
# print("Main thread completed")
# # 25. Create a class that inherits from the Thread class and execute
# # two different threads using that class.

# import threading 

# class A(threading.Thread):
    
#     def task1(self):
#         print("krishna")
        
# class B(threading.Thread):
    
#     def task2(self):
#         print("kehaw")            
        
# t1 = A()
# t2 = B()

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# # 26. Create a multithreading program where three threads perform addition,
# # subtraction, and multiplication.

# import threading

# import time

# class A(threading.Thread):
    
#     def run(self):
#         a = 9
#         b = 8
#         print(a + b)
#         time.sleep(2)
        
# class B(threading.Thread):        
        
#     def run(self):
#         c = 8
#         d = 3
#         print(c - d)
#         time.sleep(2)
        
# class C(threading.Thread):        
                
#     def run(self):
#         e = 9
#         f = 3
#         print(e * f)
#         time.sleep(2)
        
# t1 = A()
# t2 = B()
# t3 = C()

# t1.start()
# t2.start()
# t3.start()

# print("Executing")

# # 27. Create a multithreading program using a shared variable and 
# # demonstrate how the Lock mechanism prevents multiple threads from
# # modifying it simultaneously.

# import threading

# count = 0

# lock = threading.Lock()

# def increment():
#     global count

#     for i in range(100000):
#         lock.acquire()
#         count = count + 1
#         lock.release()

# t1 = threading.Thread(target=increment)
# t2 = threading.Thread(target=increment)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Final Count:", count)

# # ==========================================
# # SECTION 5: PDBC (Q28–Q35)
# # ==========================================

# # 28. Write a Python program to connect to a MySQL database using
# # mysql-connector-python and display a successful connection message.



# # 29. Connect Python with MySQL and create a database named company_db and a table named employees with ID, Name, Age, and Salary columns.

# # 30. Accept employee details from the user and insert them into the employees table using Python.

# # 31. Fetch and display all employee records using execute() and fetchall().

# # 32. Accept an employee ID from the user and display the corresponding employee details using a parameterized SQL query.

# # 33. Create a Python program to update an employee's salary and delete an employee using their ID.

# # 34. Insert an employee record into the database and demonstrate the difference between commit() and rollback().

# # 35. Create a menu-driven Employee Management System using Python and MySQL with the following operations:
# #     1. Add employee.
# #     2. Display all employees.
# #     3. Search employee by ID.
# #     4. Update employee salary.
# #     5. Delete employee.
# #     6. Exit.

# try:
#     print('A')
# finally:
#     print('B')
    
#     data = 'onentwon'
# print(len(data.splitlines()))
# #     Use database connectivity, cursor execution, exception handling, and transaction management.