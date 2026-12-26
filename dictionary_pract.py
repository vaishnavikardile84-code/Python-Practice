# ==========================================
# PYTHON DICTIONARY PRACTICE (Q1–Q10)
# LEVEL: BASIC TO ADVANCED
# ==========================================


# ==========================================
# Q1. DICTIONARY CREATION AND ACCESS
# ==========================================
# Create an employee dictionary with:
# ID, Name, Age, Department, Salary.
#
# Tasks:
# 1. Print the complete dictionary.
dic = {"ID" : 11, "Name" : "Vaish" , "Dept" : "MCA","Salary" : 50000}
# 2. Access employee name using its key.
print(dic["Name"])
# 3. Access salary using get().
print(dic.get("Salary"))
# 4. Try accessing a missing key "experience"
#    using [] and get().
# print(dic["exprience"]) keyerror
# 5. Observe the difference between both methods.

# ==========================================
# Q2. ADD, UPDATE AND DELETE
# ==========================================
products = {
    "Laptop": 55000,
    "Mobile": 20000,
    "Tablet": 30000
}
# Tasks:
# 1. Add Keyboard with price 1500.
products.update({"Keyboard" : 1500})
print(products)

# 2. Update Laptop price to 60000.
products.update({"Laptop" : 60000})
print(products)

# 3. Add multiple products using update().

products.update({"Bluetoth": 900, "Charger": 500})
print(products)

# 4. Remove Mobile using pop().

products.pop("Mobile")
print(products)

# 5. Remove the last inserted item using popitem().
products.popitem()
print(products)

# 6. Delete Tablet using del.
del products["Tablet"]

# 7. Clear the dictionary using clear().
products.clear()
print(products)
# ==========================================
# Q3. EXPLORE DICTIONARY METHODS
# ==========================================
student = {
    "name": "Priya",
    "age": 22,
    "course": "BCA",
    "marks": 85
}

student = {
    "id": 101,
    "name": "Vaish",
    "age": 22,
    "course": "BCA",
    "marks": 85
}

# 1. Display all keys using keys().
print(student.keys())
# 2. Display all values using values().
print(student.values)
# 3. Display all key-value pairs using items().
print(student.items())
# 4. Check whether "course" exists.
print("course" in student)
# 5. Use setdefault() to add "city": "Pune".
print(student.setdefault("city : pune"))
# 6. Use setdefault() again on "name" with another value.
# 7. Observe whether the original name changes.


# ==========================================
# Q4. DICTIONARY COPYING
# ==========================================
original = {
    "Python": 90,
    "SQL": 85,
    "Excel": 80
}

# Tasks:
# 1. Create a copy using copy().
# 2. Update SQL marks in the copied dictionary.
# 3. Print both dictionaries.
# 4. Check whether changes affect the original.
# 5. Create another dictionary using assignment.
# 6. Update one value and observe the difference.


# ==========================================
# Q5. DICTIONARY CONSTRUCTORS
# ==========================================

# Tasks:
# 1. Create a dictionary using dict().
# 2. Create a dictionary using fromkeys()
#    with five subjects and default value 0.
# 3. Create two lists:
#    subjects = ["Python", "SQL", "Excel", "Power BI"]
#    marks = [85, 90, 78, 88]
# 4. Convert both lists into a dictionary using zip().
# 5. Print the final dictionary.


# ==========================================
# Q6. CALCULATE DICTIONARY STATISTICS
# ==========================================
sales = {
    "Monday": 2500,
    "Tuesday": 4000,
    "Wednesday": 1800,
    "Thursday": 5000,
    "Friday": 3200
}

# Tasks:
# 1. Calculate total sales.
# 2. Calculate average sales.
# 3. Find maximum sales.
# 4. Find minimum sales.
# 5. Find the day with the highest sales.
# 6. Count total dictionary entries.
#
# Explore: sum(), max(), min(), len(), loops.


# ==========================================
# Q7. CHARACTER FREQUENCY COUNTER
# ==========================================
word = "programming"

# Tasks:
# 1. Count the frequency of each character.
# 2. Store character frequencies in a dictionary.
# 3. Find the most frequent character.
# 4. Find the least frequent character.
# 5. Count the total unique characters.


# ==========================================
# Q8. MERGE TWO DICTIONARIES
# ==========================================
department1 = {
    "Rahul": 45000,
    "Priya": 50000,
    "Amit": 40000
}

department2 = {
    "Sneha": 55000,
    "Rahul": 60000,
    "Karan": 42000
}

# Tasks:
# 1. Merge both dictionaries using update().
# 2. Merge them using the | operator.
# 3. Observe what happens when duplicate keys exist.
# 4. Create a new dictionary containing employees
#    earning more than 45000.


# ==========================================
# Q9. DICTIONARY COMPREHENSION
# ==========================================
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Tasks:
# 1. Create a dictionary containing numbers and squares.
# 2. Create a dictionary containing numbers and cubes.
# 3. Create a dictionary of even numbers and their squares.
# 4. Create a dictionary of numbers greater than 5
#    and their multiplication by 10.


# ==========================================
# Q10. NESTED DICTIONARY PROJECT
# ==========================================
students = {
    101: {
        "name": "Rahul",
        "course": "BCA",
        "marks": 85
    },
    102: {
        "name": "Priya",
        "course": "MCA",
        "marks": 92
    }
}

# Tasks:
# 1. Add a third student.
# 2. Display all student names.
# 3. Display students scoring above 80.
# 4. Update a student's marks.
# 5. Delete a student.
# 6. Calculate average marks.
# 7. Find the student with highest marks.
# 8. Search for a student using ID.
# 9. Count total students.
# 10. Display the complete student database.


# ==========================================
# END OF DICTIONARY PRACTICE
# ==========================================
# 
# 
a = [10, 20, 30]

print(id(a))