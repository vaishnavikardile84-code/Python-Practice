# ==========================================
# PYTHON FUNCTIONAL PROGRAMMING
# 30 PRACTICE QUESTIONS
# ==========================================

# TOPIC 1: LAMBDA FUNCTIONS

# Q1. Create a lambda function to calculate the square of a number.
# Example: Input: 5 | Output: 25

sq = lambda n : n ** 2
print(sq(5))

# Q2. Create a lambda function to check whether a number is even or odd.
# Example: Input: 8 | Output: Even

check = lambda num : "Even" if num % 2 == 0 else "Odd"
print(check(8))

# Q3. Create a lambda function to find the greater of two numbers.
# Example: Input: 15, 25 | Output: 25

gretest = lambda a , b : "a is gretest" if a > b else "b is gretest" 
print(gretest(3,2))  

# Q4. Given a list of numbers, sort the list in descending order using lambda.
numbers = [12, 5, 30, 8, 20]

greter = lambda : sorted(numbers, reverse= True)
greter()

# Q5. Given a list of dictionaries containing product names and prices,
# sort the products by price using lambda.
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500}
]

price = lambda: sorted(products,key=lambda x: x["price"],reverse=True)


# ==========================================
# TOPIC 2: MAP FUNCTION
# ==========================================

# Q6. Use map() to calculate the square of every number in a list.
numbers = [2, 3, 4, 5, 6]

sq = map(lambda x : x ** 2 , numbers)

print(list(sq))

# Q7. Use map() to convert all names in a list into uppercase.

names = ["vaishnavi", "priya", "riya", "sneha"]

li = map(lambda x : x.upper() , names)
print(list(li))

# Q8. Use map() to add 10 to every number in a list.
numbers = [5, 10, 15, 20]

add = map(lambda x : x + 10, numbers) 

print(list(add))

# Q9. You have a list of product prices.
# Use map() to apply a 10% discount to every product.
prices = [1000, 2000, 3000, 4000]

discount = map(lambda x : x - (x * 10 //100), prices)
print(list(discount))

# Q10. You have a list of employee dictionaries.
# Use map() to extract only employee names.
employees = [
    {"name": "Amit", "salary": 25000},
    {"name": "Sneha", "salary": 35000},
    {"name": "Rahul", "salary": 30000}
]

dic = map(lambda x :x["name"], employees)

print(list(dic))

# ==========================================
# TOPIC 3: FILTER FUNCTION
# ==========================================

# Q11. Use filter() to extract all even numbers from a list.
numbers = [10, 15, 20, 25, 30, 35, 40]

even = filter(lambda x : x % 2 == 0 , numbers)
print(list(even))

# Q12. Use filter() to find numbers greater than 50.
numbers = [20, 60, 45, 80, 30, 100]

greter = filter(lambda x : x > 50 , numbers)
print(list(greter))

# Q13. Use filter() to extract names containing more than 5 characters.
names = ["Amit", "Vaishnavi", "Riya", "Sneha", "Priyanka"]

duplicate = filter(lambda x : len(x) > 5, names) 

print(list(duplicate))

# Q14. You have employee records.
# Use filter() to find employees whose salary is greater than 30000.
employees = [
    {"name": "Amit", "salary": 25000},
    {"name": "Sneha", "salary": 45000},
    {"name": "Rahul", "salary": 35000},
    {"name": "Priya", "salary": 28000}
]

greter = filter(lambda x : x["salary"] > 30000 , employees)

print(list(greter))

# Q15. You have a list of product prices.
# Use filter() to find products with prices between 1000 and 5000.
prices = [500, 1500, 2500, 6000, 4000, 8000]

price = filter(lambda x : x < 5000 and x > 1000, prices)
print(list(price))

# ==========================================
# TOPIC 4: REDUCE FUNCTION
# ==========================================

# Import reduce from functools before solving these questions.

# Q16. Use reduce() to calculate the sum of all numbers.
from functools import reduce

numbers = [10, 20, 30, 40, 50]

sum = reduce(lambda x , y : x + y, numbers)
print(sum)

# Q17. Use reduce() to find the maximum number in a list.
numbers = [15, 80, 25, 100, 45]

max = reduce(lambda x , y : x  if x > y else y  , numbers)
print(max)

# Q18. Use reduce() to calculate the product of all numbers.
numbers = [2, 3, 4, 5]

product = reduce(lambda x , y : x * y  , numbers)
print(max)

# Q19. You have a list of shopping expenses.
# Use reduce() to calculate the total expense.
expenses = [500, 1200, 800, 1500, 2000]

product = reduce(lambda x , y : x + y  , expenses)
print(product)
# Q20. Use reduce() to combine all words into a single string.
words = ["Python", "is", "easy", "to", "learn"]

product = reduce(lambda x , y : x + y  , words)
print(product)


# ==========================================
# TOPIC 5: FUNCTION COMPOSITION
# ==========================================

# Q21. Create two functions:
# First function adds 10 to a number.
# Second function multiplies a number by 2.
# Combine both functions so the output of the first
# function becomes the input of the second.


# Q22. Create two functions:
# First function calculates the square of a number.
# Second function adds 5 to the result.
# Use function composition to combine them.


# Q23. Create three functions:
# First function adds 5.
# Second function multiplies by 2.
# Third function subtracts 3.
# Combine all three functions and calculate the final result.


# ==========================================
# TOPIC 6: RECURSION
# ==========================================

# Q24. Write a recursive function to calculate the factorial of a number.
# Example: Input: 5 | Output: 120


# Q25. Write a recursive function to calculate the sum of numbers
# from 1 to n.
# Example: Input: 5 | Output: 15


# Q26. Write a recursive function to print numbers from 10 to 1.


# Q27. Write a recursive function to reverse a string.
# Example: Input: "python" | Output: "nohtyp"


# Q28. Write a recursive function to calculate the nth Fibonacci number.
# Example: Input: 6 | Output: 8
# Assume the sequence starts with 0, 1, 1, 2, 3, 5, 8.


# ==========================================
# FINAL COMBINED CHALLENGES
# ==========================================

# Q29. You have a list of employee salaries.
# Use filter() to select salaries greater than 30000.
# Then use map() to increase the selected salaries by 10%.
# Finally, use reduce() to calculate their total.
#
# salaries = [20000, 35000, 40000, 25000, 50000]


# Q30. You have a list of product prices.
# Use lambda, filter(), map(), and reduce() together.
#
# Tasks:
# 1. Filter products with prices greater than 1000.
# 2. Apply a 15% discount to the selected prices.
# 3. Calculate the total discounted amount.
#
# prices = [500, 1500, 2000, 3000, 5000]