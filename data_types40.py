# #     # LIST QUESTIONS (1-10)

# #     "1. Remove Duplicates: Remove duplicate elements from a list without using set(). Preserve the original order.",

# li = [12,34,56,77,55,12,56,34]

# li2 = []

# for i in li :
#     if i not in li2:
#         li2.append(i)
# print(li2)    

# set(li) 

# x = set(li).intersection()
# print(list(x))
        
# #     "2. Find Second Smallest: Find the second-smallest element from a list

# li = [12,34,4,2,1,34]

# li.sort()
# print("smallest",min(li))
# print("Second smallest : ",li[1])

# #     "2. Find Second Smallest: Find the second-smallest element from a list without using sort() or min().",
    
# li = [ 2,12,9 ,8, 10]

# largest = 0
# smallest = 0

# for i in li:
#     if i > largest:
#         smallest = largest
#         largest = i
#     elif i > smallest and i != largest:
#         smallest = i
        
# print("Second largest : ", smallest)
# print("Largest : ", largest) 

# #     "3. Move Zeros to the End: Move all zeros to the end of a list without changing the order of other elements.",

# li = [12,56,0,23,2,0,12]

# li1 = []
# li2 = []

# for i in li:
#     if i != 0:
#         li1.append(i)
#     elif i == 0:
#         li2.append(i)
# print(li1 + li2)        


# #     "4. Rotate a List: Rotate a list to the right by K positions.",

# li = [12,23,11,12,32,10]

# r = li[-2:] + li[:4]
# print(r)        
        
# #"5. Given two lists, create three lists containing common elements, elements unique to the first list, and 
# # elements unique to the second list.",

# li1 = [ 23,21,12,22,21,32]
# li2 = [ 32,22,21,43,32,22]

# common = set(li1) & set(li2)
# print("common from both", common)

# unique1 = set(li1) - set(li2)
# print("Unique from first", unique1)

# unique2 = set(li2) - set(li1)
# print("Unique from first", unique2)

# #     "6. Flatten a Nested List: Convert a nested list into a single list. Example: [[1, 2], [3, 4], [5, 6]] -> [1, 2, 3, 4, 5, 6].",
# li = [[1, 2], [3, 4], [5, 6]]

# new = []

# for i in li:
#     new.extend(i)
# print(new)    

# #     "7. Find Frequency of Every Element: Count the occurrence of every element in a list without using count().",

# li2 = [ 32,22,21,43,32,22]

# visited = []

# for i in li2:
    
#     if i not in visited:
        
#         count = 0

#         for j in li2:
#             if i == j:
#                 count += 1
            
#         visited.append(i)    
            
#         print(i ," occurs", count , "times")            

# #     "8. Find Pairs with a Given Sum: Find all pairs of elements whose sum equals a given target.", 10

# li = [2, 4, 3, 5, 7, 8]
# target = 10

# for i in range(len(li)):
    
#     for j in range(i + 1,len(li)) :
#         if  li[i] + li[j] == target :
#             print(li[i] + li[j])
            

# #     "9. Split a List into Equal Parts: Divide a list into K approximately equal parts.",

# li = [10, 20, 30, 40, 50, 60, 70]
# k = 3

# print(li[:2])
# print(li[2:4])
# print(li[4:7])


# print(len(li) // k )

# #     "10. Shopping Cart System: Create a shopping cart program using lists. Add products, 
# # remove products, update quantities, display products, and calculate the total number of items.",

# cart = ["oil", "sugar","detergent"]

# count = 0
# for i in cart:
#     count = count + 1    

# cart.append("spices")
# cart.remove("oil")
# cart.extend(["oilextra", "tourmic","jeera","rai"])
# print("total quantity :", len(cart))
# cart[cart.index("sugar")] = "salt"
# print(count)
# print(cart)


# #     # TUPLE QUESTIONS (11-20)

# #     "11. Find Second Largest: Find the second-largest element from a tuple without using sort() or max().",

# t = (12, 45, 23, 67, 34, 89, 56)

# largest = 0
# second_largest = 0

# for i in t :
#     if i > largest:
#         second_largest = largest
#         largest = i
#     elif i > second_largest and i != largest:
#         second_largest = i
        
# print("Largest : ", largest)
# print("Second Largest :" , second_largest)
        

# #"12 Count how many times each element 
# # appears in a tuple without using count().",

# t = (12, 45, 23, 67, 34, 89, 56, 12, 45)

# visited = []

# for i in t:
#     if i not in visited:
#         count = 0

#         for j in t:
#             if i == j:
#                 count += 1

#         visited.append(i)
#         print(i, "appears", count, "times")
        
# #     "13. Find Index Positions: Find all index positions of a particular element in a tuple without using index().",

# t = (12,21,13,14,15)

# for i in t:
#     print(t.index(i))

# #"14. Remove an Element: Remove a particular element from a tuple and create a new tuple without converting it into a list.",

# t = (12,45,64,2,11)

# t3 = (t[0:2] + t[3:5])
# print(t3)

# #"15. Merge Tuples Without Duplicates: Merge two tuples and create a new tuple containing only unique elements while preserving order.",

# tup1 = (12,23,34,45,56)
# tup2 = (21,23,14,25,56)

# tup3 = []

# for i in tup1:
#     if i not in tup3:
#         tup3.append(i)
# for j in tup2:
#     if j not in tup3:
#         tup3.append(j)
        
# print(tuple(tup3))        

# #     "16. Nested Tuple Searching: Given a nested tuple, find a particular element and display its position.",
# tup = (12, 23, 34, (23, 34, 56, 22))

# found = False

# for index, values in enumerate(tup):
#     if isinstance(values, tuple):
#         for indexs, value in enumerate(values):
#             if value == 56:
#                 print("Element found:", value)
#                 print("Outer index:", index)
#                 print("Inner index:", indexs)
#                 found = True

# if not found:
#     print("Not found")

# # #     "17. Sort a Tuple of Tuples: Sort a tuple of tuples based on the second element of each inner tuple.",

# # tup = ((23,45), (23,42), (23,35), (46,89))

# # for i in range(len(tup)):
# #     for j in range(i + 1, len(tup)):
# #         if tup[i][1] > tup[j][1]:
# #             tup[i], tup[j] = tup[j], tup[i]

# # print(tuple(tup))
    
# #     "18. Tuple Unpacking: Given a tuple containing student
# # details, unpack values into separate variables. Use extended unpacking.",

# tup = (12,23,234,456,54,5)

# first , *middle , last = tup

# print(first)
# print(*middle)
# print(last)

# #     "19. Find Common Elements: Find common elements between three tuples without using sets.",

# tup1 = (12,23,34,34)
# tup2 = (34,53,23,12)
# tup3 = (12,34,23,11,12)

# tup4 = []

# for i in tup1:
#     for j in tup2:
#         for k in tup3:
#             if i == j == k:
#                 if i not in tup4:
#                     tup4.append(i)
# tup4 = tuple(tup4)                    
# print(tup4)
    
# #     "20. Student Records System: Store student ID, name, age, and marks in tuples.
# # Find the highest scorer, calculate average marks, and search students using ID.",

# tup1 = (121, 'vaish',22, 84,)
# tup2= ( 122, 'rani' , 23 , 85)
# tup3= (123,'yogita' , 24,89)

# t = (tup1 ,tup2 , tup3)

# highest = 0
# for i in t:

#     if i[3] > highest:
#         highest= i[3] 
                
# print("srudent name :",i[1])
# print("heighest marks :", highest)

# count = 0
# total = 0  
      
# for i in t:

#     total = total + i[3]
#     count = count + 1
    
# avg = total / count

# print("Average:", avg)     

# # id = int(input("Enter a id : "))
# for i in t:
#     if i[0] == id:
#         print("name of student : ",i[1]) 
            
# #     # SET QUESTIONS (21-30)

# #"21. Remove Duplicates: Remove duplicates from a list using a set and convert the result back into a list.",

# t = (12, 45, 16, 78, 12, 99)

# t = set(t)
# t = list(t)
# print(t)

# #"22. Find Common Elements: Find common elements between three sets using set operations.",

# set1 = {12, 23, 34, 45, 56}
# set2 = {23, 34, 56, 67, 78}
# set3 = {11, 23, 34, 89, 56}

# common = set1 & set2 & set3
# print(common)

# #     "23. Find Unique Elements: Find elements that exist in the first set but not in the second set.",

# print(set1 - set2)

# #     "24. Symmetric Difference: Find elements that exist in either of two sets but not in both. Solve using an operator and a method.",

# print(set1 ^ set2)

# #     "25. Check Subset and Superset: Check whether one set is a subset or superset of another set.",

# print(set2.issubset(set1))
# print(set1.issuperset(set2))

# #     "26. Remove Common Elements: Remove all common elements between two sets and display the remaining elements separately.",

# set1 = {12, 23, 34, 45, 56}
# set2 = {23, 34, 56, 67, 78}

# print(set1 - set2)
# print(set2 - set1 )

# #"27. Find Missing Values: Given a set containing numbers from 1 to N with some missing values, find all missing numbers.",

# numbers = {1, 2, 4, 6, 7, 9, 10}
# N = 10

# sets = set()

# for i in range(1,N +1):
#     if i not in numbers:
#         sets.add(i)
# print(sets)

# #     "28. Set Operations on Multiple Sets: Given three sets,
# # find elements common to all three, common to exactly two,
# # and unique to each set.",

# set1 = {10, 20, 30, 40, 50}
# set2 = {20, 30, 60, 70, 80}
# set3 = {20, 30, 40, 90, 100}

# # 1. Common to all three sets
# common_all = set1 & set2 & set3
# print("Common to all:", common_all)

# # 2. Common to exactly two sets
# common_two = ((set1 & set2) |(set2 & set3) |(set1 & set3)) - common_all

# print("Common to exactly two:", common_two)

# # 3. Unique to set1
# unique1 = set1 - (set2 | set3)
# print("Unique to set1:", unique1)

# # 4. Unique to set2
# unique2 = set2 - (set1 | set3)
# print("Unique to set2:", unique2)

# # 5. Unique to set3
# unique3 = set3 - (set1 | set2)
# print("Unique to set3:", unique3)

# #"29.Accept a string and 
# # find all unique characters using a set.
# # Also count the number of unique characters.",

# name = input("Enter a name : ")

# unique = set()

# for char in name:
#     if char not in unique:
#         unique.add(char)
        
# print("Unique elements are : ",unique)        
# print("Count is :", len(unique))       
            
# #"30. Given three students' 
# # registered courses, find courses common to all, registered
# # by at least two, registered by only one, and all unique courses.",

# student1 = {"Python", "SQL", "Power BI", "Excel"}
# student2 = {"Python", "SQL", "Tableau", "Excel"}
# student3 = {"Python", "Java", "SQL", "Power BI"}

# common_courses = (student1 & student2 & student3)
# print("Common courses :", common_courses)

# common_course = (student1 & student2) | (student3 & student2) | (student1 & student3)
# print("reg y only one stud Common courses :", common_course)

# unique_course1 = student1 - (student2 | student3)
# print("unique course of student1 :", unique_course1)

# unique_course2 = student2 - (student3 | student1)
# print("unique course of student1 :", unique_course2)

# unique_course3 = student3 - (student2 | student1)
# print("unique course of student1 :", unique_course3)

# #     # DICTIONARY QUESTIONS (31-40)

# #     "31. Merge Two Dictionaries: Merge two dictionaries without using update(). If keys are repeated, 
# # the second dictionary's value should overwrite the first.",

dict1 = {
    "name": "Vaishnavi",
    "age": 22,
    "course": "BCA",
    "city": "Pune"
}

dict2 = {
    "age": 23,
    "course": "Data Analytics",
    "college": "Kiran Academy"
}

dict3 = dict1 | dict2
print(dict3)
#     # 32. Find Maximum and Minimum Values:
#     # Find the keys having the highest and lowest values without using max() or min().

employees = { "Rahul": 45000, "Sneha": 65000,"Amit": 35000,"Priya": 85000,"Rohit": 55000}

large = 0 
small  = list(employees.values())[0]


highest_employee = ""
lowest_employee = ""

for name , salary in employees.items():
        if salary > large:
            large = salary
            highest_employee = name
            
        if salary < small :
            small = salary
            lowest_employee = name
           
print("small : ",lowest_employee ,small)                
print("Large : ",highest_employee , large)            
            
#     # 33. Frequency Counter:
    # Count the frequency of every character in a string using a dictionary.

text = "programming"
freq = 0
count = {}

for i in text:
    if i not in count :
        count[i] = 1
    else:
        count[i] = count[i] + 1
print(count)        
        
#     # 34. Sort Dictionary by Values:
#     # Sort the dictionary according to its values in ascending and descending order.

students = {
    "Rahul": 75,
    "Sneha": 90,
    "Amit": 45,
    "Priya": 85,
    "Rohit": 60
}

ascending = {}

values = sorted(students.values())

for value in values:
    for name, marks in students.items():
        if marks == value:
            ascending[name] = marks

print(ascending)
