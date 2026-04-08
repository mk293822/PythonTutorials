# ============================================
# INPUT FUNCTION ⌨️
# ============================================

# input() is used to get data from the user

name = input("Enter your name: ")
print("Hello", name)

# --------------------------------------------
# IMPORTANT ⚠️
# input() ALWAYS returns STRING
# --------------------------------------------

age = input("Enter your age: ")

print(age)          # still string
print(type(age))    # <class 'str'>

# --------------------------------------------
# CONVERT INPUT TO NUMBER
# --------------------------------------------

age = int(age)      # convert to integer

print(age + 5)      # now works as number

# --------------------------------------------
# MULTIPLE INPUTS
# --------------------------------------------

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)

# --------------------------------------------
# FLOAT INPUT
# --------------------------------------------

price = float(input("Enter price: "))
print("Price:", price)

# --------------------------------------------
# SIMPLE EXERCISE
# --------------------------------------------

# Task:
# 1. Ask user name
# 2. Ask user age
# 3. Print message

name = input("Your name: ")
age = int(input("Your age: "))

print(f"Hello {name}, you are {age} years old")