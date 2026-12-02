# Q1. Find the second highest number in a list.

numbers = [10, 25, 45, 78, 90, 90, 56]
unique = set(numbers)
sorted_numbers = sorted(unique, reverse=True)

print("Second Highest:", sorted_numbers[1])


# Q2. Find the second lowest number in a list.

numbers = [45, 12, 67, 89, 23, 10, 10]
unique = set(numbers)
sorted_numbers = sorted(unique)

print("Second Lowest:", sorted_numbers[1])


# Q3. Remove duplicates from a list.

numbers = [10, 20, 30, 20, 40, 10, 50]

unique_numbers = list(set(numbers))

print("Unique Numbers:", unique_numbers)


# Q4. Find the largest number without using max().

numbers = [45, 78, 12, 90, 34, 67]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest Number:", largest)


# Q5. Count the frequency of each element.

numbers = [10, 20, 10, 30, 20, 10, 40]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print("Frequency:", frequency)


# Q6. Find common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = set(list1).intersection(set(list2))

print("Common Elements:", common)


# Q7. Find unique elements from two lists.

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

unique = set(list1).symmetric_difference(set(list2))

print("Unique Elements:", unique)


# Q8. Reverse a list without using reverse().

numbers = [10, 20, 30, 40, 50]

reversed_list = numbers[::-1]

print("Reversed List:", reversed_list)


# Q9. Find the student with the highest marks.

marks = {
    "Rahul": 78,
    "Priya": 92,
    "Amit": 85,
    "Sneha": 88
}

topper = max(marks, key=marks.get)

print("Topper:", topper)
print("Highest Marks:", marks[topper])


# Q10. Convert two lists into a dictionary.

names = ["Rahul", "Priya", "Amit", "Sneha"]
marks = [78, 92, 85, 88]

student_data = dict(zip(names, marks))

print("Student Data:", student_data)