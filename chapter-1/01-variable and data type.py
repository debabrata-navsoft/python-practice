name = "Debu"
age = 27
height = 5.11
is_student = True
phone_number = None

print(name, age, height, is_student, phone_number)
print(type(name), type(age), type(height))

age = age + 1
print("Next year:", age)

x, y = 10,20
x, y = y, x
print(x, y)



# List
fruits = ["Apple", "Banana", "Cherry", "Date"]

print(fruits)
print(fruits[0])

fruits.append("Elderberry")
print(fruits)

# Tuple
colors = ("Red", "Green", "Blue")

print(colors)
print(colors[1])


# Dictionary
student = {
    "name": "Debu",
    "age": 27,
    "city": "Kolkata"
}

print(student)
print(student["name"])
print(student["age"])


# Set
numbers = {10, 20, 30, 10, 20}

print(numbers)