# if
age = 28

if age >= 18:
    print("You are eligible to vote.")


# if-else statement
age = 16

if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")


# if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Fail")


# Real world example - Login system
username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin" and password == "123456":
    print("Login successful.")
elif username == "admin":
    print("Incorrect password.")
else:
    print("Invalid username or password.")


# Nested if statements
# 1. Age and Citizenship check
age = 25
citizen = True

if age >=18:
    if citizen:
        print("You are eligible to vote.")
    else:
        print("You must be a citizen to vote.")
else:
    print("You are under 18 years old.")


# Student pass and grade check
marks = 85

if marks >= 40:
    print("You have passed.")
    if marks >= 90:
        print("Grade: A+")
    elif marks >= 80:
        print("Grade: A")
    elif marks >= 60:
        print("Grade: B")
    else:
        print("Grade: C")
else:
    print("Student failed.")


# ATM withdrawal example
balance = 10000
withdrawal_amount = 2000

if withdrawal_amount > 0:

    if withdrawal_amount <= balance:
        # balance -= withdrawal_amount
        balance = balance - withdrawal_amount
        print("Withdrawal successful.")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance.")
else:
    print("Invalid withdrawal amount.")