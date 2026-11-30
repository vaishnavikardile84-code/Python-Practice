class CoffeeCup:
    
    def __init__(self,drink_name , size):
        self.drink_name = drink_name
        self.drink_size = size       
        
    def describe(self):
        
        print("Drink Name : ", self.drink_name)
        print("Size of drink", "small" , "Or" , "Large : " , self.drink_size)
        
drink1 = CoffeeCup("Mastani","Large")
drink1.describe() 

print("----------------------------------------------------")


class Book:
    def __init__(self,title,author,is_checked_out = False):
        self.title = title
        self.author = author
        self.is_checked_out = is_checked_out 
      
    def check_out(self):
        self.is_checked_out = True
        print("Book checked out:", self.is_checked_out)

    def return_book(self):
        self.is_checked_out = False
        print("Book returned:", self.is_checked_out)
   
book1 = Book("Overthinking","Gwendoline Smith")  
book1.check_out()
book1.return_book()  

print("----------------------------------------------------")
        
            
class PetFeeder:
    def __init__(self, pet_name , meals_fed = 0):
        self.pet_name = pet_name
        self.meals_fed = meals_fed
        
    def feed(self):
        self.meals_fed +=1
        print("meal increased by one : ",self.meals_fed)
        
cat_feeder =  PetFeeder("Cat")
cat_feeder.feed()

print("----------------------------------------------------")

         
class Thermostat:
    
    def __init__(self,room_name,celcius = 35):
        self.room_name = room_name
        self.celcius = celcius
        
    def rises_temp(self, rises):
        self.celcius += rises
        print("Raised Temperature:", self.celcius)  
        
    def lower_temp(self,low):
        self.lower = low
        
        self.celcius -= low
        print("Lowest Temprature is : ",self.celcius )
         
day1 = Thermostat("Hall" , celcius= 56)  
day1.rises_temp(5)
day1.lower_temp(10)           


print("----------------------------------------------------")

class Shopping:
    
    def __init__(self):
        self.items = []  
        
    def add_items(self, *items):
           self.items.extend(items) 
           print("Inserted items:",self.items)   
           
    def count_items(self):
        count = len(self.items)
        print("Count of items :", count)
        
cart = Shopping()
cart.add_items(10,80,70)
cart.count_items()             
                                                   