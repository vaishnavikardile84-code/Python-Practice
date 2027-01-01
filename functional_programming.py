from functools import reduce


# 1. Lambda Function

square = lambda x: x ** 2

print("Lambda Function:")
print(square(5))


# 2. Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print("\nRecursion:")
print(factorial(5))


# 3. Map Function

numbers = [1, 2, 3, 4, 5]

result = map(lambda x: x * 2, numbers)

print("\nMap Function:")
print(list(result))


# 4. Filter Function

numbers = [10, 15, 20, 25, 30]

result = filter(lambda x: x % 2 == 0, numbers)

print("\nFilter Function:")
print(list(result))


# 5. Reduce Function

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda x, y: x + y, numbers)

print("\nReduce Function:")
print(result)


# 6. Function Composition

def add(x):
    return x + 10


def multiply(x):
    return x * 2


result = multiply(add(5))

print("\nFunction Composition:")
print(result)


# 7. Decorators

def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello, Vaishnavi!")


print("\nDecorator:")
greet()