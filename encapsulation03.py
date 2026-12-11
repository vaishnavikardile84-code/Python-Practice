# Practice coding questions

# 1. Create a Student class with a private name and private marks. Add methods to display the details and update
# marks. Marks must be between 0 and 100.
class student:
    
    def __init__(self, marks , name):
        
        self.__name = name
        self.__marks = marks
    
    def display(self):
        
        print(self.__marks)
        print(self.__name) 
        
    def update_method(self):
        if self.__marks >= 0 and self.__marks <= 100:
            print("marks :", self.__marks)
        else:
            print("Invalid Marks")  
        
obj = student(78, "vaish")
obj.display()           


# 2. Create a BankAccount class with a private balance. Add deposit(), withdraw() and check_balance() methods.
# Reject zero or negative transaction amounts.

class BankAccount:
    
    def __init__(self, balance):
        self.__balance = balance
        
    def deposite(self,amount):
        self.__balance = self.__balance + amount
        
            
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")

        elif amount > self.__balance:
            print("Insufficient balance")

        else:
            self.__balance -= amount
        print("Withdrawal successful")

account = BankAccount(50)

account.__balance
# account.deposite(25)
# account.withdraw(25)            
            
            
            
    
# 3. Create an Employee class with private employee_id and salary. Add getter methods and a setter that accepts
# only a positive salary.

class Employee:
    
    def __init__(self,id,salary):
        self.__emp_id = id , 
        self.__salary = salary
        
    def setter(self):
        if self._salary > 0:
            return self._salary
        
    def getter(self):
        print("salary", self._salary)
        
obj = Employee()        
obj.setter()
obj.getter()                
        
# 4. Create a Mobile class with a private password. Add methods to verify the password and change it only when the
# old password is correct.



# 5. Create a Car class with private speed. Add accelerate() and brake() methods. Speed must never become
# negative and must not exceed 180.
# 6. Create a Product class with private name and price. Use @property to read the price and a setter to reject a
# price less than or equal to zero.
# Python OOP • Encapsulation Page 12
# 7. Create a LibraryBook class with a private availability status. Add issue_book() and return_book() methods. A
# book cannot be issued twice without being returned.
# 8. Create a Wallet class with private balance. Add add_money() and spend_money() methods. Spending must not
# exceed the available balance.
# 9. Create an ElectricityBill class with private units. Add a setter that rejects negative units and a method to
# calculate the bill using your own slab rates.
# 10. Create a ShoppingCart class with a private total and private item count. Add methods to add an item, remove
# an item and display the cart summary. Do not allow the total or item count to become negative.
# 9. Interview questions