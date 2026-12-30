# Using f-string
name = "Debu"
age = 27

print(f"My name is {name} and my age is {age}.")


# Input using input()
name = input("Enter your name: ")

print("Welcome,", name)

# Input age 
age = int(input("Enter your age: "))
print(f"Next year, you will be {age + 1}.")

# Input two numbers and add them
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2
print("Addition: ", result)

# Student information
name = input("Enter student name: ")
age = int(input("Enter student age: "))
marks = float(input("Enter student marks: "))

print("\nStudent Information:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Marks: {marks}")