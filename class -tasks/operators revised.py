# # Python Operator Challenge
# # Created by Vaishnavi Kardile

# print("===== PYTHON OPERATOR CHALLENGE =====")

# x = int(input("Enter the first number: "))
# y = int(input("Enter the second number: "))

# print("\n--- Arithmetic Operators ---")
# print("Addition:", x + y)
# print("Subtraction:", x - y)
# print("Multiplication:", x * y)
# print("Division:", x / y if y != 0 else "Cannot divide by zero")
# print("Floor Division:", x // y if y != 0 else "Cannot divide by zero")
# print("Remainder:", x % y if y != 0 else "Cannot divide by zero")

# print("\n--- Comparison Operators ---")
# print("x is greater than y:", x > y)
# print("x equals y:", x == y)

# print("\n--- Logical Operators ---")
# print("Both numbers are positive:", x > 0 and y > 0)
# print("At least one number is positive:", x > 0 or y > 0)

# print("\n--- Bitwise Operators ---")
# print("Bitwise AND:", x & y)
# print("Bitwise OR:", x | y)
# print("Bitwise XOR:", x ^ y)

# print("\n--- Membership and Identity ---")
# numbers = [x, y]
# print("Is x present in the list?", x in numbers)
# print("Are x and y the same object?", x is y)

# print("\n===== CHALLENGE COMPLETED =====")


a = 17
b = 5

print(a / b) #3.4

print(a // b) #3
print(a % b) #2
print(2 ** 3 ** 2) #12

x = 10
y = 10.0
z = True

print(x == y) #TRUE
print(x is y)#FALSE 
print(z == 1)#TRUE
print(z is 1)

x = 8
x += 4 #12
x *= 2 #24
x //= 5 #4
x **= 2 #16

print(x)

a = 0
b = 10

print(a and b) #0
print(a or b) #10
print(b and 5) #5
print(not a or b < 5) #t

x = 6
y = 3

print(x & y) #2
print(x | y) #7
print(x ^ y) #5


data = [1, 2, [3, 4]]

print(2 in data) #t
print(3 in data) #f
print(3 in data[2]) #f
print(5 not in data) #t

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b) #t
print(a is c) #f
print(a == c) #f
print(a is not c) #t

x = 7
y = 4

result = "Even" if x % 2 == 0 else "Odd"

print(result)
print(x > y and x < 10) #t
print(x < y or y == 4) #t

x = 10
y = 5

z = x > y and x & y or x ^ y

print(z)
print(3 // 4 + 2 ** 3 * 2)
print(not (x == y) and y % 2 == 1)