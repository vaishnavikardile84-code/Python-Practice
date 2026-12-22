# Q1
print("Name: Vaishnavi")
print("Age: 22")
print("College: Gandhi College")
print("Course: BCA")

# Q2
number = 25
price = 99.50
name = "Vaishnavi"
is_student = True

print(number, type(number))
print(price, type(price))
print(name, type(name))
print(is_student, type(is_student))

# Q3
name = input("Enter your name: ")
city = input("Enter your city: ")
print("My name is", name, "and I live in", city)

# Q4
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum:", num1 + num2)

# Q5
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Q6
a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))

print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)

# Q7
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area:", length * width)

# Q8
number = int(input("Enter a number: "))
print(number % 2 == 0)

# Q9
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

# Q10
x = 10
x += 5
x *= 2
x -= 4
x //= 2
print(x)

# Q11
principal = float(input("Enter principal: "))
rate = float(input("Enter rate: "))
time = float(input("Enter time: "))

print("Simple Interest:", principal * rate * time / 100)

# Q12
a = input("Enter first value: ")
b = input("Enter second value: ")

a, b = b, a
print("a =", a)
print("b =", b)

# Q13
result = 10 + 3 * 2 ** 2 - 8 // 4
print(result)

# Q14
age = int(input("Enter your age: "))
print(age >= 18 and age <= 60)

# # Q15
# num1 = float(input("Enter first number: "))
# operator = input("Enter operator (+, -, *, /): ")
# num2 = float(input("Enter second number: "))

# if operator == "+":
#     print(num1 + num2)
# elif operator == "-":
#     print(num1 - num2)
# elif operator == "*":
#     print(num1 * num2)
# elif operator == "/":
#     print(num1 / num2)
# else:
#     print("Invalid operator")

a = int('25') , 5
print(a)