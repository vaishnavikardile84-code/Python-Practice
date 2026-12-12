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
        
        
        
        
        
        
        
        
        
        
                   
        
       
                 
        