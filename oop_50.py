#---------------------------ENCAPSULATION---------------------------------

class BankAccount:
    def __init__(self,balance):
        self.__balance =  balance
        
    def deposit(self,amount):
        
        if amount <= 0:
            print("Enter a valid amount") 
            return self.__balance
        
        self.__balance += amount
        return self.__balance
           
    def  withdraw(self, amount):
        
        if amount <= 0:
            print("Enter a valid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else : self.__balance -= amount 
        return self.__balance
        
    def display(self):
        print(self.__balance )
         
acount1 = BankAccount(6000)
acount1.deposit(-500)
acount1.withdraw(8000)

# Question 2/5 – Encapsulation: Create a Student class with private attributes __name and __marks, 
# use getters to access them and a setter to update marks with validation (marks must be between 0 and 100).

class Student():
    def __init__(self, name , marks):
        self.__name = name
        self.__marks = marks
        
    def set_marks(self,marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
            return marks
        else:
            print("Invalid marks")
        
    def get_name(self):
        return self.__name 
       
    def get_marks(self):
        return self.__marks   
                  
stud1 = Student('vaish',85)
stud1.set_marks(99)
print(stud1.get_name())
print(stud1.get_marks())

# Create an Employee class with private attributes __name, __employee_id, and __salary; 
# provide getters for all attributes and a setter that updates salary only if it is greater than zero.            

class Employee():
    def __init__(self, name , employee_id , salary):
        self.__name = name
        self.__employee_id = employee_id
        self.__salary = salary
        
    def set_salary(self,salary):
        if salary > 0 :
            self.__salary = salary
        else :
            print("Enter a valid salary")
            return salary            
    
    def get_salary(self):
        return self.__salary
    
    def get_emp_id(self):
        return self.__employee_id
    
    def get_name(self):
        return self.__name
    
emp1 = Employee('vaishuu',121,45000)

emp1.set_salary(5000)
print(emp1.get_salary())
print(emp1.get_name())
print(emp1.get_emp_id())  
                
       
        
# Create a Product class with private attributes __product_name and __price; create getters and a setter that 
# allows price updates only when the new price is greater than zero.            
        
class Product():
    def __init__(self, pname , price):
        self.__product_name = pname
        self.__price = price
        
    def price_setter(self, price):
        
        if price <= 0:
            print("Enter a valid price")
        else:
            self.__price = price
        
    def get_price(self):
        return self.__price 
    
    def get_name(self):
        return self.__product_name

product1 = Product('vaishnavii', 250)
product1.price_setter(300)
print("Product price : ",product1.get_price())
print("Producr name : ",product1.get_name())

# Create a LibraryBook class with private attributes __title, __author, and __is_available; create getters and 
# methods to issue and return a book, ensuring an already-issued book cannot be issued again.
class LibraryBook:
    
    def __init__(self, title, author, is_available):
        self.__title = title
        self.__author = author
        self.__is_available = is_available

    def issue_book(self):
        if self.__is_available == True:
            self.__is_available = False
            print("Book issued successfully")
        else:
            print("Book is already issued")

    def return_book(self):
        if self.__is_available == False:
            self.__is_available = True
            print("Book returned successfully")
        else:
            print("Book is already available")

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_availability(self):
        return self.__is_available


book1 = LibraryBook("Python", "Dravid", True)

print("Book:", book1.get_title())
print("Author:", book1.get_author())

book1.issue_book()
book1.issue_book()

book1.return_book()

print("Available:", book1.get_availability())            
                
#---------------------------INHERITANCE---------------------------------
                
# Create a Vehicle parent class with a start() method and 
# a Car child class that inherits from Vehicle and has an additional drive() method.

class Vehicle:
        
    def start(self):
        print("Car is starting")

class Car(Vehicle):
        def driver(self):
            print("Driver is driving")        
             
obj1 = Car()
obj1.start()
obj1.driver()
      
# Create a Person parent class with name and age attributes, 
# and a Student child class that inherits them and adds a course attribute.                       
        
class Person:
    def __init__(self,name , age):
        self.name = name
        self.age = age
        
class Student(Person):
    def __init__(self,name ,age, course):
        super().__init__(name,age)
        self.course = course

person = Student('vaish',21, 'MCA')    
print(person.name)
print(person.age)
print(person.course)

# Create an Employee parent class with name and salary attributes, and Manager and Developer
# child classes that inherit from it, each with an additional department or programming-language attribute.

class Employee:
    def __init__(self, name ,salary):
        self.name = name
        self.salary = salary
        
class Manager(Employee):
    def __init__(self, name, salary, department,programming_lang):
        super().__init__(name, salary)
        self.department = department
                
class Developer(Employee): 
    def __init__(self, name, salary, department , programming_lang):
        super().__init__(name, salary)
        self.programming = programming_lang
        self.department = department        
        
emp = Developer('vaish', 45000, 'it', 'Python')
print(emp.department)
print(emp.name)
print(emp.salary)
print(emp.programming)

# Create an Animal parent class with a sound() method, and Dog and Cat child classes that inherit 
# from it and override the sound() method. 

class Animal:
    
    def sound(self):
        print("Animal sounds")

class Dog(Animal):
    def sound(self):
        print("Dog Barks..")
        
class Cat(Animal):
    def sound(self):
        print("Meowww")
        
dog1 = Dog()
cat1 = Cat()        

dog1.sound()
cat1.sound()                  
   
#Create a Shape parent class with an area() method, and Circle and Rectangle child classes that inherit from it and calculate their respective areas.  
   
class Shape:
    def area(self):
        print("Calculating area")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        result = 3.14 * self.radius * self.radius
        print("Circle area:", result)


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        result = self.length * self.width
        print("Rectangle area:", result)


circle1 = Circle(5)
rectangle1 = Rectangle(10, 5)

circle1.area()
rectangle1.area()

# Create a Payment parent class with a pay() method, and CreditCard and UPI child classes that override pay() with different payment messages.
       
class Payment:
    def pay(self):
        print("Payment") 
                         
class credit_Card(Payment):
    def pay(self):
        print("Paying by credit card...")
        
class UPI(Payment):
    def pay(self):
        print("Paying with UPI...")
obj = credit_Card()
obj2 = UPI()
obj.pay() 
obj2.pay()       
        
# Create a Vehicle parent class with a start() method, and Car and Bike child classes
# that override start() to display different starting messages.
    
class Vehical:
    def start(self):
        print("starting...") 
class Car(Vehical):
    def start(self):
        print("Starting car...")
class Bike(Vehical):        
    def start(self):
        print("Starting bike...")
        
car1 = Car()
car1.start()

bike = Bike()
bike.start() 

# Create a Book class with a pages attribute and overload
# the + operator using __add__() to add the page counts of two Book objects. 
    
class Book:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages

b1 = Book(120)
b2 = Book(100)

result = b1 + b2
print("Total pages:", result)     

# Create a Money class with an attribute amount.
# 1. Create two objects: m1 = Money(500) and m2 = Money(300).
# 2. Define the __add__() method.
# 3. Use m1 + m2 to add their amounts.
# 4. Print the total amount.  
            
    
# class Money():
    
#     def __init__(self, amount):
#         self.amount = amount
        
#     def __add__(self, other):
#         return self.amount + self.other
    
# m1 = Money(250)
# m2 = Money(500)

# print(m1 + m2)
        
class Calculator:
    
    def add(self, a = 0 , b= 0 , c = 0):
        self.a = a
        self.b = b
        self.c = c
        
        return a + b + c
    
cal = Calculator()
print(cal.add(1,2,3))  

class Calculator2:
    
    def add(self, * args):
        total = 0
        for i in args:
            total = total + i
        return total

obj = Calculator()
print("Total :",obj.add(12,12,12))            
        
# Create two classes, Dog and Cat. Both classes should have a sound() method.
# Create a function make_sound() that accepts an object and calls its sound() method.

class Dog:
    def sound(self):
        print("barkss..bhuu bhuu bhuu bhooooo....")
    
class Cat:
    def sound(self):
        print("Meoww , meowww meowwwwwwwwwww...")
        
s1 = Dog()
s2 = Cat()
        
def make_sound(obj):
    obj.sound()

make_sound(s1)
make_sound(s2)  
    

# Question 21/50: Create an abstract class Shape using ABC and @abstractmethod,
# define an abstract method area(),
# then create a Circle child class that implements area()
# to calculate the area using its radius.           
        
from abc import ABC , abstractmethod

class Shape(ABC):
    
    @abstractmethod 
    def area(self, r):
        pass  
          
class Circle(Shape):
    def area(self, r):
        print("area :", 3.14 * r * r) 
        
s1 = Circle()
s1.area(3)               
 
# Create an abstract class Payment with an abstract method pay(). Create two child classes,
# UPIPayment and CardPayment, and implement pay() differently in each class.                        
               
from abc import ABC ,abstractmethod 

class Payment(ABC):
    @abstractmethod
    def pay():
        pass
    
class UPI_payment(Payment):
    def pay(self):
        print("Paying by UPI...")
        
class CardPayment(Payment):
    def pay(self):
        print("Paying by Card..")       
    
p1 = UPI_payment()
p1.pay()  

p2 = CardPayment()
p2.pay()

# create an abstract class Employee with abstract methods calculate_salary() and display_details().
# Create a child class FullTimeEmployee that implements both methods
# and calculates salary using basic salary and bonus.
      
from abc import ABC ,abstractmethod

class Employee(ABC):
    
    @abstractmethod
    def calculate_salary(self):
        pass
    
    @abstractmethod
    def display_details(self):
        pass
    
class FullTimeEmployee(Employee):
    
    def __init__(self, name, salary, bonus):
        self.name = name
        self.salary = salary
        self.bonus = bonus
        
    def calculate_salary(self):
        return self.salary + self.bonus
    
    def display_details(self):
        print("Employee name:", self.name)
        print("Basic salary:", self.salary)
        print("Bonus:", self.bonus)
        print("Total salary:", self.calculate_salary())    
       
emp1 = FullTimeEmployee('vaish',45000,5000)
emp1.calculate_salary()
emp1.display_details()

# Create an abstract class Appliance with an abstract method turn_on().
# Create child classes Fan and WashingMachine, and implement turn_on()
# differently in each.
            
from abc import ABC , abstractmethod

class Application(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class Fan(Application):
    
    def turn_on(self):
        print("Fan turning on...")
  
class Washing_Machine(Application):
    def turn_on(self):
        print("Turning on Washing machine...")
        
obj1 = Fan()
obj1.turn_on()

obj2 = Washing_Machine()
obj2.turn_on()
                         
# Create an abstract class Database with an abstract method connect().
# Create child classes MySQL and PostgreSQL and implement connect() differently in each.

from abc import ABC , abstractmethod

class Database(ABC):
    @abstractmethod
    def connect(self):
        pass
    
class Mysql(Database):
    def connect(self):
        print("Connecting mysql..")
        
class PostgreSQL(Database):
    def connect(self):
        print("Connecting Poatgre...")
    
device = PostgreSQL()
device.connect()

device2 = Mysql()
device2.connect()

# Create an abstract class Notification with an abstract method send().
# Create child classes EmailNotification and SMSNotification, and implement send() differently in each.

from abc import ABC , abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self):
        pass
        
class EmailNotification(Notification):

    def send(self):
        print("Sending email notification..")

class SMSNotification(Notification):
    def send(self):
        print("Sending sms notification...")
        
        
a = SMSNotification()
a.send()

b = EmailNotification()
b.send()   

# Create an abstract class Employee with abstract methods calculate_salary() and work().
# Add a normal method company_policy() that displays a common company policy.
# Create child classes Developer and Manager with different salary calculations and work descriptions.
# Create objects of both classes and demonstrate all three methods.

from abc import ABC , abstractmethod

class Employee(ABC):
    @abstractmethod
    
    def calculate_salary(self):
        pass
    @abstractmethod
    
    def work(self):
        pass
    
    def company_policy(self):
        print("No work from home only work from office")
    
class Developer(Employee):
    
    def calculate_salary(self, salary):
        self.salary = salary
        print("Salary of developer is :" , salary)
        
    def work(self, working):
        self.working = working
        print("Working profession :", working) 
        
class Manager(Employee):
    def calculate_salary(self,salary):
        self.salary = salary
        print("Salary of Employee :", salary)
        
    def work(self, working):
        self.working = working
        print("Manager", working)
        
developer1 = Developer()
developer1.work('Python developer')
developer1.calculate_salary(50000)
developer1.company_policy()
        
        
developer2 = Manager()
developer2.work('Security')
developer2.calculate_salary(78000)   
developer2.company_policy()     
                   
# Create an abstract class Vehicle with a constructor that stores brand and model, and an abstract method start().
# Create Car and Bike child classes that use super() to initialize the parent attributes and implement start() differently.
# Create objects of both classes and display their brand, model, and start behaviour.       
 
from abc import ABC , abstractmethod 
 
class Vehical(ABC):
    def __init__(self,brand , model):
        self.brand = brand
        self.model = model
        
    @abstractmethod
    def start(self):
        pass
    
class Car(Vehical):
    
    def __init__(self, brand, model):
        super().__init__(brand, model)
        
    def start(self):
        print("Starting car....!")
        print("Brand of car", self.brand)
        print("Model of car : ", self.model)
            
class Bike(Vehical):
    def __init__(self, brand, model):
        super().__init__(brand, model)
        
    def start(self):
        print("Brand of bike", self.brand)
        print("Model of bike : ", self.model)
        print("Bike is starting...!")
        
maruti = Car('maruti','cv')  
maruti.start()

ktm = Bike('ktm','suv')
ktm.start()  
             

# Question 29/– Abstraction
# Create an abstract class Notification with:

# A constructor that stores recipient.
# An abstract method send_notification().
# A normal method display_recipient().
# Create two child classes:

# EmailNotification
# WhatsAppNotification
# Implement send_notification() differently in both child classes.
# Create objects and demonstrate all methods. 

from abc import ABC, abstractmethod

class Notification(ABC):
    def __init__(self, recipient):
        self.recipient = recipient
        
    @abstractmethod
    def send_notification(self):
        pass
    
    def display_recipient(self):
        pass

class EmailNotification(Notification):
    
    def __init__(self, recipient):
        super().__init__(recipient)       
    
    def send_notification(self):
        print("Sending notification on Email")
        
    def display_recipient(self):
        print("recipient :", self.recipient)

class WhatsappNotification(Notification):
    
    def __init__(self, recipient):
        super().__init__(recipient)
    
    def send_notification(self):
        print("Notifying whatsapp")
    
    def display_recipient(self):
        print("Displaying recipient:",self.recipient)  
        
Device = EmailNotification("vaishnavi@gmail.com")
Device.send_notification()
Device.display_recipient()

Device2 = WhatsappNotification("Atharv : Sent you message")
Device2.send_notification()
Device2.display_recipient()          
            
# **Q31/:** Create an abstract `Payment` class with `amount`, abstract method `process_payment()`,
# and concrete method `display_amount()`. Create `CreditCardPayment`, `UPIPayment`,
# and `NetBankingPayment` child classes with different payment implementations, then
# demonstrate polymorphism using a list and loop.     

from abc import ABC , abstractmethod

class Payment(ABC):
    def __init__(self,amount):
        self.amount = amount
    
    @abstractmethod
    def process_payment(self):
        pass
    
    def display_amount(self):
        print("displaying amount :", self.amount)
    
class CreditCardPayment(Payment):

    def process_payment(self):
        print("Credit Card Payment..." , self.amount)
        
class UPI_Payment(Payment):
    
    def process_payment(self):
        print("Paying amount through UPI payment...", self.amount)       

        
class NetBankingPayment(Payment):
    def process_payment(self):
        print("Paying amount through NetBanking payment...", self.amount)       
      
pay = CreditCardPayment(500)

pay1 = UPI_Payment(500)
pay1.process_payment()

pay2 = NetBankingPayment(500)
pay2.process_payment()

paid = [ pay , pay1 , pay2 ]

for payment in paid:
    payment.display_amount()
    payment.process_payment()
    print("----------------------------")

# Q32/ – Abstraction + Inheritance
# Create an abstract class Employee with a constructor storing name and salary, an abstract method calculate_salary(), and a concrete method display_details(). Create FullTimeEmployee and PartTimeEmployee child classes that calculate salary differently based on their working arrangements. Demonstrate both classes using objects. 💪


from abc import ABC, abstractmethod

class Employee(ABC):
    
    def __init__(self, name ,salary ):
        self.name= name     
        self.salary = salary
        
    @abstractmethod
    def calculate_salary(self):    
        pass
    
    def display_details(self):
        print("Name :", self.name)
    
class FullTimeEmployee(Employee):
        
    def calculate_salary(self): 
            print("salary :", self.salary)               
            
class PartTimeEmployee(Employee):
    def __init__(self, name, salary, rate , hour):
        super().__init__(name, salary, )
        self.rate = rate
        self.hour = hour
        
    def calculate_salary(self): 
            print("salary :", self.rate * self.hour)               
            
emp1 = FullTimeEmployee('Vaish',55000)             
emp1.calculate_salary()
emp1.display_details()  

emp2 = PartTimeEmployee('atharv', 50000, 9 , 100)
emp2.calculate_salary()
emp2.display_details()          
        

# Q33/ – Abstraction + Real-world Scenario
# Create an abstract class Database with a constructor storing database_name, an abstract method connect(), and a concrete method display_database(). Create MySQLDatabase and MongoDBDatabase child classes that implement connect() differently, then create objects and demonstrate all methods.

from abc import ABC, abstractmethod

class Database(ABC):
    def __init__(self, db_name):
        self.db_name = db_name
        
    @abstractmethod
    def connect(self):
        pass
        
    def display_databases(self):
        print("database:", self.db_name)
        
class MySQLDataBase(Database):
    def __init__(self, db_name, ):
        super().__init__(db_name)
    
    def connect(self):
        print("Connector")
        
    def display_databases(self):
        print("db_name :", self.db_name)    
        
class MongoDbDatabases(Database):
    
    def connect(self):
        print("conecting")  
        
    def display_databases(self):
        print("database name : ", self.db_name)

data =  MySQLDataBase('sql')
data.connect()
data.display_databases()

data2 = MongoDbDatabases('postgreys')
data2.connect()
data2.display_databases()


                     
        
        