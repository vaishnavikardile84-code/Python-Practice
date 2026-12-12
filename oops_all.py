
# 1. Student Management System
# Create a Student class with:
# - Instance variables: name, roll_no, marks.
# - Create a constructor to initialize student details.
# - Create a method display_details() to display student information.
# - Create three student objects and display their details.
class Student:
    
    def __init__(self,name,roll_no , marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        
    def display(self):
        print("Name : " , self.name)
        print("Roll number : " , self.roll_no)
        print("marks :" ,self.marks)
        
stud1 = Student("Vaishnavi",121,98)
stud1.display()
print("------------------------------")        

stud2 = Student("Rani",122,99) 
stud2.display()           
print("------------------------------")        
stud3 = Student("Punam", 123, 97) 
stud3.display()           

# 2. Bank Account – Encapsulation
# Create a BankAccount class with:
# - Private variable __balance.
# - Constructor to initialize account holder name and balance.
# - Create deposit() method to add money.
# - Create withdraw() method to withdraw money.
# - Create display_balance() method.
# - Do not allow withdrawal if the amount exceeds the available balance.
class BankAccount:
    
    def __init__(self, balance, holder_name):
        self.__balance = balance
        self.holder_name = holder_name

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.__balance and amount > 0:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def display_balance(self):
        print("Account Holder:", self.holder_name)
        print("Available Balance:", self.__balance)


account1 = BankAccount(10000, "Vaish")

account1.deposit(50)
account1.withdraw(500)
account1.display_balance()

# 3. Employee Salary – Inheritance
# Create a parent class Employee with:
# - Variables: name, employee_id, salary.
# - Method display_employee().
# Create a child class Manager with:
# - Additional variable department.
# - Method display_manager().
# Use inheritance to access the parent class properties and methods.

class Employee:
    
    def __init__(self,name,employe_id,salary):
        self.name = name
        self.employee_id  = employe_id
        self.salary = salary
        
    def display_employee(self):
        print("name",self.name)
        print("employee_id",self.employee_id)
        print("Employee salary", self.salary)
    
class manager(Employee):  
    def __init__(self,name,employee_id,salary,department):
        super().__init__(name,employee_id,salary)
        self.department = department   
     
    def display_manager(self):
        print("department" ,self.department)       
    
obj1 = manager("Vaish",121,5000,"IT")
obj1.display_manager()
obj1.display_employee()


# 4. Payment System – Polymorphism
# Create three classes:
# - CreditCard
# - UPI
# - NetBanking
# Each class should have a method called payment().

# Implement the method differently in each class to display the respective payment method.

# Call the same method using different objects.
class Creditcard:
    def payment(self):
        print("cash")
    
class UPI:
    def payment(self):
        print("phone pay")
    
class NetBanking:
    def payment(self):
        print("upi")    
           
obj1 = Creditcard()
obj2 = UPI()
obj3 = NetBanking()

obj1.payment()
obj2.payment()
obj3.payment()    


# 5. Vehicle Management – Method Overriding
# Create a parent class Vehicle with a method start().

# Create three child classes:
# - Car
# - Bike
# - Bus
# Override the start() method in each child class with different messages.
# Create objects and call the methods.

class Vehical:
    
    def start(self):
        print("Starting")
        
class Bike(Vehical):
    def start(self) :
        super().start()
        print("Self start")   
        
class Bus(Bike):
    def start(self):
        super().start()
        print("key start") 
        
class Car(Bus):
    def start(self):
        super().start()
        print("Key Start")                        

vehical1 = Car()
vehical1.start()

# 6. Shape Calculator – Abstraction
# Create an abstract class Shape using the ABC module.

# Requirements:
# - Create an abstract method calculate_area().
# - Create a child class Rectangle.
# - Create a child class Circle.
# - Implement calculate_area() differently in both child classes.
# - Create objects and calculate their areas.

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14 * self.radius * self.radius


# Creating objects
r1 = Rectangle(10, 5)
c1 = Circle(7)

print("Rectangle Area:", r1.calculate_area())
print("Circle Area:", c1.calculate_area())


# 7. Library Management – Constructor and Methods
# Create a Book class with:
# - Instance variables: book_name, author, price.
# - Constructor to initialize book details.
# - Method display_book().
# - Method apply_discount(discount) to reduce the book price.
# Create three book objects and demonstrate all methods.

class Book:
    
    def __init__(self,name,author,price):
        self.book_name = name
        self.author = author
        self.price = price
        
    def display_book(self):
        print("Name of the book:", self.book_name)
        print("Author of the book :", self.author)
        print("price : " , self.price)
        
    def apply_discount(self,amount):
        total_Amt = self.price - amount   
        print("total amt " , total_Amt) 
        
book1 = Book("Vaish The Queen","nick jonas",300)
book1.display_book()
book1.apply_discount(250)    

book2 = Book("The Great Maratha","dr.arvind ",500)
book2.display_book()
book2.apply_discount(50)   

book3 = Book("Power of great thoughts","Brahmah Kumari",400)
book3.display_book()
book3.apply_discount(30)     

        
# 8. Hospital Management – Multilevel Inheritance
# Create three classes:
# - Person: Store name and age.
# - Doctor: Inherit from Person and add specialization.
# - Surgeon: Inherit from Doctor and add operation experience.
# Display all information using methods.

class Person:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
class Doctor(Person):
    
    def __init__(self, name, age,specialization):
        super().__init__(name, age)
    
        self.specialization =  specialization
        
    
class surgon(Doctor):
    
    def __init__(self, name, age, specialization, exprience):
        super().__init__(name, age,specialization)
        self.exprience = exprience
            
    def display(self):
        print("name :",self.name)
        print("age:", self.age)
        print("surgary exprience:", self.exprience)  
        print("Specialization",self.specialization)      

patient = surgon("Vaish", 22, "Dentist", 5)

patient.display()


# 9. Employee Access – Encapsulation and Inheritance
# Create a parent class Employee with:
# - Private variable __salary.
# - Constructor to initialize employee details.
# - Method get_salary() to access salary.
# - Method set_salary() to update salary with validation.
# Create a child class Developer that inherits from Employee and adds a programming language variable.
# Display developer information and salary.
class Employee:
    
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")


class Developer(Employee):

    def __init__(self, salary, programming_lang):
        self.programming_lang = programming_lang
        super().__init__(salary)

    def display_details(self):
        print("SALARY:", self.get_salary())
        print("Programming Language:", self.programming_lang)


emp1 = Developer(45000, "Python")

emp1.display_details()

emp1.set_salary(50000)

emp1.display_details()         
        
# 10. Food Ordering System – All-in-One OOP
# Create an abstract class FoodOrder.

# Requirements:
# 1. Create an abstract method calculate_bill().
# 2. Create a child class PizzaOrder.
# 3. Create a child class BurgerOrder.
# 4. Use constructors to initialize food quantity and price.
# 5. Implement calculate_bill() differently in both child classes.
# 6. Use encapsulation for the order quantity.
# 7. Create objects for both food types.
# 8. Display the final bill.
from abc import ABC, abstractmethod

class FoodOrder(ABC):

    @abstractmethod
    def calculate_bill(self):
        pass


class PizzaOrder(FoodOrder):

    def __init__(self, quantity, price):
        self.__quantity = quantity
        self.price = price

    def calculate_bill(self):
        return self.__quantity * self.price


class BurgerOrder(FoodOrder):

    def __init__(self, quantity, price):
        self.__quantity = quantity
        self.price = price

    def calculate_bill(self):
        return self.__quantity * self.price


# Creating objects

customer1 = PizzaOrder(2, 200)
customer2 = BurgerOrder(3, 100)

print("Total payment of Pizza:", customer1.calculate_bill())
print("Total payment of Burger:", customer2.calculate_bill())
