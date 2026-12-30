# Program to reverse a string

def reverse_string(text):
    reversed_text = text[::-1]
    return reversed_text


user_input = input("Enter a string: ")

result = reverse_string(user_input)

print("Original String:", user_input)
print("Reversed String:", result)