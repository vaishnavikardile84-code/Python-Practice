
# # 1. LIST – 10 Questions

# **Q1.** Create a shopping cart containing 5 products and add one more product using the appropriate method.
Shopping_cart = ["sugur","old","poha","maida","Soap"]

Shopping_cart.append("Santoor")
print(Shopping_cart)

# **Q2.** A customer cancels an order; remove the cancelled product from the shopping cart using `remove()`.

Shopping_cart.remove("Soap")
print(Shopping_cart)

# **Q3.** A customer removes the last product from their cart; use the appropriate method and display the removed product.

print(Shopping_cart.pop())
print(Shopping_cart)

# **Q4.** A restaurant updates its menu by inserting a new dish at index 2; perform this operation using the appropriate method.
menu = ["Nudles", "Manchurooin", "chai", "coffee" , "chos","poatoroll"]

menu.insert(2,"maggiie")
print(menu)

# **Q5.** An employee changes their registered name in a company record; update the name at a particular index in a list.

emp_record = [ "Hitesh" , "Gaurav" , "Knika", "Chintamani"]
emp_record[2] = "Kanika Sharama"
print(emp_record)

# **Q6.** A school wants to arrange student marks in ascending order and then descending order; use the appropriate method.

marks = [ 89,56,76,48,39,98,91]

marks.sort()
print("Decending order : " , marks)

marks.sort(reverse = True)
print("Ascending order : " , marks)

# **Q7.** A company wants to display its employee names in reverse order without manually changing their positions; use the appropriate method.
emp_record = [ "Hitesh" , "Gaurav" , "Knika", "Chintamani"]
emp_record.reverse()
print(emp_record)

# **Q8.** A student wants to know how many times the marks 85 appear in their result list; use the appropriate method.

marks = [ 89,85,56,76,48,85,39,98,91]
print(marks.count(85))

# **Q9.** A company wants to find the position of a particular employee's name in its employee list; use the appropriate method.

emp_record = [ "Hitesh" , "Gaurav" , "Knika", "Chintamani"]
print(emp_record.index("Gaurav"))

# **Q10.** A shopping application wants to create an independent backup of a customer's cart and clear the original cart without affecting the backup; use the appropriate methods.
Shopping_cart = ["sugur", "old", "poha", "maida", "Soap"]

back_up = Shopping_cart.copy()

Shopping_cart.clear()

print("Original:", Shopping_cart)
print("Backup:", back_up)

# **Methods covered:**
# `append()`, `extend()`, `insert()`, `remove()`, `pop()`, `clear()`, `index()`, `count()`, `sort()`, `reverse()`, `copy()`.

# # 2. TUPLE – 10 Questions

# Remember: Tuples are immutable. You cannot directly modify their elements.

# **Q11.** Create a tuple containing the seven days of the week and display the total number of days.

days = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")

print(len(days))

# **Q12.** A company stores employee ID numbers in a tuple; check whether employee ID 105 exists in the tuple.

id = (101,102,103,104,105,106)
print(105 in id)

# **Q13.** A student has received marks `(85, 90, 75, 90, 85, 90)`; count how many times 90 appears.

marks = (85, 90, 75, 90, 85, 90)

print(marks.count(90))

# **Q14.** A hotel stores room numbers in a tuple; find the index position of room number 205.

room_num = (101,102, 103,104,205)
print(room_num.index(205)) 

# **Q15.** A company stores an employee's name, age, salary and department in a tuple; access and display each value separately.

emp_details = ("vaish", "22" , 45000 , "IT")
for i in emp_details:
    print(i)


# **Q16.** A student wants to combine two tuples containing first-semester and second-semester subjects into one tuple.
sem1 = ("Eng" , "Languages" , "Python")
sem2 = ("OPPS" , "Android dev" , "PHP")

print(sem1 + sem2)


# **Q17.** A company maintains two tuples containing employee IDs; repeat the first tuple's records three times and display the result.

tup1 = (12,13,14,15)

print(tup1 * 3)

# **Q18.** A restaurant stores its menu in a tuple; convert the tuple into a list, add a new dish, and convert it back into a tuple.

menu = ("Nudles", "Manchurooin", "chai", "coffee" , "chos" , "poatoroll")

menu = list(menu)

menu.append("wada")

menu = tuple(menu)

print(menu)

# **Q19.** A bank stores transaction records in a nested tuple; access and display a particular transaction amount.

trans = (25000,35000,(5000,200),45000)
print(trans[2][0])

# **Q20.** A company receives employee details as a tuple; unpack the tuple into separate variables and display each employee detail.
emp_details = ("vaish", "22" , 45000 , "IT")

name , age, salary , Company = emp_details

print(name)
print(age)
print(salary)
print(Company)

# **Methods and operations covered:**
# `count()`, `index()`, `len()`, `max()`, `min()`, `sum()`, `sorted()`, concatenation (`+`), repetition (`*`), membership (`in`), slicing, unpacking, tuple conversion.

# Note: Tuples have only two built-in methods: `count()` and `index()`. The remaining exercises cover useful tuple operations and built-in functions.

# # 3. DICTIONARY – 10 Questions

# **Q21.** Create an employee record containing employee ID, name, department and salary; add a new key called `joining_year`.

emp_record = { "emp_id" : 123 , "name" : "Vaish" , "department" : "IT" , "Salary" : 45000}

emp_record.update({"Joining_year" : 2027})

print(emp_record)

# **Q22.** A company wants to update an employee's salary from ₹25,000 to ₹30,000 using the appropriate method.
salary =  {"emp_salary": 25000}

salary.update({"emp_salary":30000})

print(salary)

# **Q23.** A student record contains name, age and marks; display all dictionary keys using the appropriate method.
stu_record = {"name" : "vaish" , "age" : 22 , "marks" : 98}

print(stu_record.keys())

# **Q24.** A shopping application stores product names and prices; display all product prices using the appropriate method.
Shopping_cart = {"sugur" : 40 , "Rava" : 45 , "Oil" : 200}

print(Shopping_cart.values())

# **Q25.** A school stores student names and marks; display all student names and marks together using the appropriate method.

school = {"roshni" : 98, "shree" : 89, "kanya" : 75}
print(school.items())

# **Q26.** A company wants to retrieve an employee's salary using `get()` and display a default message if the salary key does not exist.
salary = {"emp_salary" : 25000}

print(salary.get("emp_salary" ,"emp_salary not found"))

# **Q27.** A library removes a book record using its book ID and displays the removed information using the appropriate method.

library = {"Book1": 121 , "book2" : 122, "book3" : 123} 

print(library.pop("book2"))

# **Q28.** A company wants to remove the most recently inserted employee record and display the removed key-value pair.

emp_record = { "emp_id" : 123 , "name" : "Vaish" , "department" : "IT" , "Salary" : 45000}
print(emp_record.popitem())

# **Q29.** A restaurant receives a new menu dictionary; merge it into the existing menu dictionary using the appropriate method.

menu = {"Nudles": 100,"chai": 20}

new_menu = {"coffee": 40,"wada": 30}

menu.update(new_menu)

print(menu)

# **Q30.** A student wants to create an independent copy of their marks dictionary, remove all entries from the original dictionary, and display both dictionaries.
marks = {"eng" : 89 , "hindi"  : 85, "chemistry" : 78}

t_marks = marks.copy()

marks.clear()

print("Original:", marks)
print("Backup:", t_marks)

# **Methods covered:**
# `keys()`, `values()`, `items()`, `get()`, `update()`, `pop()`, `popitem()`, `clear()`, `copy()`, `setdefault()`, `fromkeys()`.

# # 4. SET – 10 Questions

# Remember: Sets store unique elements and are unordered.

# **Q31.** A college has a list of student registration numbers containing duplicates; convert it into a set to get unique registration numbers.

stud = [121,121,123,124,125]

stud = set(stud)

print(stud)

# **Q32.** A company has a set of employees and wants to add a new employee ID; use the appropriate method.
emp_list = {"ruchika", "nichay" , "popatlal" , "Atmaram"}
emp_list.add("radha")
print(emp_list)

# **Q33.** A college wants to add multiple new student IDs to an existing set; use the appropriate method.

id = {12,13,14,15,16,17,18}
id.update([18,19,17])
print(id)

# **Q34.** A shopping application wants to remove a product from a set using `remove()` and handle the situation when the product does not exist.

Shopping_cart = {"sugur", "Rava", "poha" , "Oil"}
try : 
    
    Shopping_cart.remove("poha")
    print(Shopping_cart)
    
except KeyError:
    print("Product does not exist")    


# **Q35.** A company wants to remove an employee ID without generating an error if the ID does not exist; use the appropriate method.
id = {12,13,14,15,16,17,18}

id.discard(12)
print(id)

# **Q36.** A school wants to randomly remove one
# registered student ID from a set and display the removed ID.
id = {12,13,14,15,16,17,18}
print(id.pop())


# **Q37.** Two colleges have separate sets of students; find all unique students registered across both colleges using the appropriate method.
col1 = {"a","b","c"}

col2 = {"x","c","a"}

print(col1.union(col2))



# **Q38.** Two companies have employee ID sets; find the employee IDs common to both companies using the appropriate method.

comp1 = {12,13,14,15,16,17,18}
comp2 = {12,13,16,23,45}

print(comp1.intersection(comp2))


# **Q39.** A college has two sets of students; find students who registered in the first college but not in the second college.

stud1 = {"a","b","c","d"}

stud2 = {"x","c","a"}

print(stud1.difference(stud2))

# **Q40.** A company wants to find employee IDs that belong to either one of two departments but not both; use the appropriate method.

emp_id1 = {12,13,14,15,16,17,18}
emp_id2 = {12,13,14,15,16,17,89,18}

print(emp_id1.symmetric_difference(emp_id2))