# # Q1. ZeroDivisionError
# # Ask the user to enter two numbers and divide them.
# # Handle division by zero.

# print("Starting")
# try:
#     num1 = int(input("Enter num 1 :"))
#     num2 = int(input("Enter num 2 :"))

#     div = num1 / num2 
#     print(div)
    
# except ZeroDivisionError:
#     print("You can not divide value by zero")
    
# finally :
#     print("Program executed succesfully")    


# # Q2. ValueError
# # Ask the user to enter their age and convert it into an integer.
# # Handle invalid input.

# print("Star")
# try :
#     age = int(input("Enter your age :"))
    
#     print(age)
    
# except ValueError :
#     print("Enter a int value ")
    
# finally:
#     print("Program exceted successfully")

# # Q3. IndexError
# # Create a list of 5 fruits.
# # Ask the user to enter an index and display the fruit.
# # Handle an invalid index.
# print( "start ")
# try:
#     fruits = ["mango", "banana", "Apple", "Coconut","Orange"]

#     idx = int(input("Enter a index "))

# except IndexError:
#     print("Enter Valid index")
    
# else:
#     print(idx)
    
# finally:
#     print("Program Excuted")    
     


# Q4. KeyError
# Create a dictionary containing student details.
# Ask the user to enter a key and display its value.
# Handle a key that does not exist.

# try:
#     dict = {"name" : "vaish", "age" : 22 , "roll_no" : 122 }

#     key = input("Enter a key ", dict.keys())

#     print(key)

# except ValueError:
#     print("Enter existing key")

# Q5. TypeError
# Create a program that tries to add an integer and a string.
# Handle the type error.
try:

    a = 23
    b = "row"

    print(a + b )
    
except TypeError:
    print("Enter a valid value")
    
else:
    print("Addition") 
    
finally :
    print("Program Executed")       
    
# Q6. FileNotFoundError
# Try to open a file named "data.txt" in read mode.
# Handle the error if the file does not exist.

try:
    
    
except : 
    
    
finally :
    
           

# Q7. AttributeError
# Create a string variable.
# Try to use the append() method on that string.
# Handle the exception.
try :
    name = "Vaishu"
    print(name.append())
    
except AttributeError:
    print("append can only work on list not string")
 
else:
    print("appended element at the end")    
        

# Q8. NameError
# Try to print a variable that has not been declared.
# Handle the exception.

try:
    
    print(akash)
except NameError:
    print("Value is not defined")
else:
    print("running code")
  
finally:
    print("Code executed")        
        

# Q9. ImportError
# Try importing a name that does not exist from a module.
# Handle the exception.

try:
    import abcd
    print(abcd)

except ImportError:
    print("Invalid Import module")
    
finally:
    print("code executed ")        
    

# Q10. ModuleNotFoundError
# Try importing a module named "unknown_module_xyz".
# Handle the exception.

try:
    import unknown_module_xyz
    
    print(unknown_module_xyz)

except ModuleNotFoundError:
    print("Invalid Import module")
    
finally:
    print("code executed ")  
    