#     # LIST QUESTIONS (1-10)

#     "1. Remove Duplicates: Remove duplicate elements from a list without using set(). Preserve the original order.",

li = [12,34,56,77,55,12,56,34]

li2 = []

for i in li :
    if i not in li2:
        li2.append(i)
print(li2)    

set(li) 

x = set(li).intersection()
print(list(x))
        
#     "2. Find Second Smallest: Find the second-smallest element from a list

li = [12,34,4,2,1,34]

li.sort()
print("smallest",min(li))
print("Second smallest : ",li[1])

#     "2. Find Second Smallest: Find the second-smallest element from a list without using sort() or min().",
    
li = [ 2,12,9 ,8, 10]

largest = 0
smallest = 0

for i in li:
    if i > largest:
        smallest = largest
        largest = i
    elif i > smallest and i != largest:
        smallest = i
        
print("Second largest : ", smallest)
print("Largest : ", largest) 

#     "3. Move Zeros to the End: Move all zeros to the end of a list without changing the order of other elements.",

li = [12,56,0,23,2,0,12]

li1 = []
li2 = []

for i in li:
    if i != 0:
        li1.append(i)
    elif i == 0:
        li2.append(i)
print(li1 + li2)        


#     "4. Rotate a List: Rotate a list to the right by K positions.",

li = [12,23,11,12,32,10]

r = li[-2:] + li[:4]
print(r)        
        
#"5. Given two lists, create three lists containing common elements, elements unique to the first list, and 
# elements unique to the second list.",

li1 = [ 23,21,12,22,21,32]
li2 = [ 32,22,21,43,32,22]

common = set(li1) & set(li2)
print("common from both", common)

unique1 = set(li1) - set(li2)
print("Unique from first", unique1)

unique2 = set(li2) - set(li1)
print("Unique from first", unique2)

#     "6. Flatten a Nested List: Convert a nested list into a single list. Example: [[1, 2], [3, 4], [5, 6]] -> [1, 2, 3, 4, 5, 6].",
list = [[1, 2], [3, 4], [5, 6]]

new = []

for i in list:
    new.extend(i)
print(new)    

#     "7. Find Frequency of Every Element: Count the occurrence of every element in a list without using count().",

li2 = [ 32,22,21,43,32,22]

visited = []

for i in li2:
    
    if i not in visited:
        
        count = 0

        for j in li2:
            if i == j:
                count += 1
            
        visited.append(i)    
            
        print(i ," occurs", count , "times")            

#     "8. Find Pairs with a Given Sum: Find all pairs of elements whose sum equals a given target.", 10

li = [2, 4, 3, 5, 7, 8]
target = 10

for i in range(len(li)):
    
    for j in range(i + 1,len(li)) :
        if  li[i] + li[j] == target :
            print(li[i] + li[j])
            

#     "9. Split a List into Equal Parts: Divide a list into K approximately equal parts.",

li = [10, 20, 30, 40, 50, 60, 70]
k = 3

print(li[:2])
print(li[2:4])
print(li[4:7])


print(len(li) // k )

#     "10. Shopping Cart System: Create a shopping cart program using lists. Add products, 
# remove products, update quantities, display products, and calculate the total number of items.",

cart = ["oil", "sugar","detergent"]

count = 0
for i in cart:
    count = count + 1    

cart.append("spices")
cart.remove("oil")
cart.extend(["oilextra", "tourmic","jeera","rai"])
print("total quantity :", len(cart))
cart[cart.index("sugar")] = "salt"
print(count)
print(cart)


#     # TUPLE QUESTIONS (11-20)

#     "11. Find Second Largest: Find the second-largest element from a tuple without using sort() or max().",

t = (12, 45, 23, 67, 34, 89, 56)

largest = 0
second_largest = 0

for i in t :
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i
        
print("Largest : ", largest)
print("Second Largest :" , second_largest)
        

#"12 Count how many times each element 
# appears in a tuple without using count().",

t = (12, 45, 23, 67, 34, 89, 56, 12, 45)

visited = []

for i in t:
    if i not in visited:
        count = 0

        for j in t:
            if i == j:
                count += 1

        visited.append(i)
        print(i, "appears", count, "times")
        
#     "13. Find Index Positions: Find all index positions of a particular element in a tuple without using index().",

t = (12,21,13,14,15)

for i in t:
    print(t.index(i))

#     "14. Remove an Element: Remove a particular element from a tuple and create a new tuple without converting it into a list.",

t = (12,45,64,2,11)



#     "15. Merge Tuples Without Duplicates: Merge two tuples and create a new tuple containing only unique elements while preserving order.",

#     "16. Nested Tuple Searching: Given a nested tuple, find a particular element and display its position.",

#     "17. Sort a Tuple of Tuples: Sort a tuple of tuples based on the second element of each inner tuple.",

#     "18. Tuple Unpacking: Given a tuple containing student details, unpack values into separate variables. Use extended unpacking.",

#     "19. Find Common Elements: Find common elements between three tuples without using sets.",

#     "20. Student Records System: Store student ID, name, age, and marks in tuples. Find the highest scorer, calculate average marks, and search students using ID.",


#     # SET QUESTIONS (21-30)

#     "21. Remove Duplicates: Remove duplicates from a list using a set and convert the result back into a list.",

#     "22. Find Common Elements: Find common elements between three sets using set operations.",

#     "23. Find Unique Elements: Find elements that exist in the first set but not in the second set.",

#     "24. Symmetric Difference: Find elements that exist in either of two sets but not in both. Solve using an operator and a method.",

#     "25. Check Subset and Superset: Check whether one set is a subset or superset of another set.",

#     "26. Remove Common Elements: Remove all common elements between two sets and display the remaining elements separately.",

#     "27. Find Missing Values: Given a set containing numbers from 1 to N with some missing values, find all missing numbers.",

#     "28. Set Operations on Multiple Sets: Given three sets, find elements common to all three, common to exactly two, and unique to each set.",

#     "29. Unique Characters: Accept a string and find all unique characters using a set. Also count the number of unique characters.",

#     "30. College Course Registration: Given three students' registered courses, find courses common to all, registered by at least two, registered by only one, and all unique courses.",


#     # DICTIONARY QUESTIONS (31-40)

#     "31. Merge Two Dictionaries: Merge two dictionaries without using update(). If keys are repeated, the second dictionary's value should overwrite the first.",

#     "32. Find Maximum and Minimum Values: Find the keys having the highest and lowest values without using max() or min().",

#     "33. Frequency Counter: Count the frequency of every character in a string using a dictionary.",

#     "34. Sort Dictionary by Values: Sort a dictionary according to its values in ascending and descending order.",

#     "35. Invert a Dictionary: Swap the keys and values of a dictionary.",

#     "36. Remove Duplicate Values: Remove duplicate values from a dictionary while preserving the first occurrence of each value.",

#     "37. Nested Dictionary: Create a student management system. Add students, update marks, delete students, search by ID, and display students scoring above 75.",

#     "38. Group Elements by Category: Given a list of words, group words according to their first character using a dictionary.",

#     "39. Combine Two Dictionaries: Given two dictionaries containing student names and marks, combine their marks. If a student exists in both, add their marks.",

#     "40. Employee Management System: Create an employee management system using nested dictionaries. Add, display, search, update salary, delete, find highest salary, calculate average salary, and display employees department-wise."

# ]
# ```