# # 1. Prime Number: Write a program to check whether a given number is prime or not.

num = 7

if num <= 1:
    print("Not prime")
for i in range(2,num):
    if num % i == 0:
        print("Not a prime")
else:
    print("Prime : ", num)



# # 2. Largest of Three Numbers: Accept three numbers and find the largest without using max().

# # 3. Palindrome Number: Check whether a given number is a palindrome without converting it into a string.

num = 121
original = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
       

# # 4. Armstrong Number: Check whether a given number is an Armstrong number.
n = 513
tmp = n
arms = 0

while tmp > 0:     
    digit = tmp % 10
    cube = digit * 3
    arm = arm + cube
    tmp = tmp // 10
if n == arm:
    print("Armnstrong")
else:
    print("Not")

# # 5. Fibonacci Series: Print the Fibonacci series up to N terms.

fib = 8

a = 0
b = 1

for i in range(fib):
    print(a)
    c = a + b
    a = b
    b = c
    
# # 6. Find Largest Element: Find the largest element from a list without using max().

# # Example: [10, 45, 20, 89, 32]

# # Output: 89

# # 7. Find Second Largest: Find the second-largest element from a list without using sort().

# # 8. Remove Duplicates: Remove duplicate elements from a list without using set().

# # Example: [10, 20, 10, 30, 20, 40]

# # Output: [10, 20, 30, 40]

# # 9. Separate Even and Odd: Create two separate lists containing even and odd numbers from the original list.

# # 10. Find Missing Number: Find the missing number from a list containing numbers from 1 to N.

# # Example: [1, 2, 3, 5, 6]

# # Output: 4


# # 11. Find Largest and Smallest: Find the largest and smallest elements from a tuple without using max() and min().

# # Example: (45, 12, 89, 23, 5, 67)

# # 12. Count Element Occurrences: Count how many times a particular element appears in a tuple without using the count() method.

# # Example: (10, 20, 10, 30, 10, 40)

# # Search element: 10

# # Output: 3
# # Section 4: Set-Based Questions (13–14)
# # 13. Find Common Elements: Find common elements between two lists using sets.

# #     Example:

# # list1 = [10, 20, 30, 40]

# # list2 = [30, 40, 50, 60]

# # Output:

#fib

n = 4

a = 0
b = 1

for i in range(n):
    print(a)
    c = a + b
    a = b
    b = c

#factorial#
n = 3        
fact = 0

for i in range(n):
    fact = n * i
    
print(fact)


num = 8
    
if num <= 1 :
    print("Not a prime")
    
for i in range(2,num):
    if num % i == 0:
        print("Not Prime")
else:
    print("prime", num)

#Armnstrong    
    
arms = 153
tmp = arms
ans = 0

while tmp > 0:
    t = tmp % 10
    cube = t ** 3
    ans = ans + cube
    tmp = tmp // 10
if arms == ans:
        print("Armstrong number")
else:
        print("Not armnstrong")
        
num = 4

if num % 2 == 0:
    print("Even")
else:
    print("Odd")     
    
palindrome = 12321
original = palindrome
rev = 0

while palindrome > 0:
    digit = palindrome % 10
    rev = rev * 10 + digit
    palindrome = palindrome // 10

if original == rev:
    print("Palindrome number")
else:
    print("Not a palindrome number")
        
n = 1234
result = 0

while n > 0:
    
    ld = 10 % n
    result = result * 10 + ld 
    n = 10 // n
    
if result == n:
        print("Palindrome")
else:
        print("Not")
        
n = 123
sum = 0

while n > 0:
    ld = n % 10
    sum = sum + ld
    n = n // 10
    
print(sum)
    
            
      
         
        
    


        


    
    
    
    
    
        
        
        
        


