# ============================================
# PYTHON VARIABLES TUTORIAL 🐍
# ============================================

# Variables are used to store data in Python.
# You don't need to declare the type explicitly.

# --------------------------------------------
# 1. BASIC VARIABLE TYPES
# --------------------------------------------

# String (text)
name = "John Doe"
print("Name:", name)

# Integer (whole number)
age = 30
print("Age:", age)

# Float (decimal number)
height = 5.9
print("Height:", height)

# Boolean (True or False)
is_student = True
print("Is Student:", is_student)


# --------------------------------------------
# 2. COLLECTION TYPES
# --------------------------------------------

# List (ordered, changeable)
fruits = ["apple", "banana", "cherry"]
print("Fruits:", fruits)

# Tuple (ordered, NOT changeable)
coordinates = (10.0, 20.0)
print("Coordinates:", coordinates)

# Dictionary (key-value pairs)
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
print("Person:", person)


# --------------------------------------------
# 3. CHECK VARIABLE TYPES
# --------------------------------------------

print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(height))      # <class 'float'>
print(type(is_student))  # <class 'bool'>


# --------------------------------------------
# 4. LOCAL vs GLOBAL VARIABLES
# --------------------------------------------

# Local variable (only works inside function)
def show_local():
    local_variable = "I am a local variable"
    print(local_variable)

show_local()

# Uncommenting below will cause error ❌
# print(local_variable)


# Global variable (accessible everywhere)
global_variable = "I am a global variable"

def show_global():
    print(global_variable)

show_global()
print(global_variable)


# --------------------------------------------
# 5. CHANGING VARIABLES
# --------------------------------------------

x = 10
print("Before:", x)

x = 20  # reassign
print("After:", x)


# --------------------------------------------
# 6. MULTIPLE VARIABLES
# --------------------------------------------

a, b, c = 1, 2, 3
print(a, b, c)

# Same value to multiple variables
x = y = z = 100
print(x, y, z)


# --------------------------------------------
# 7. SIMPLE EXERCISE FOR STUDENTS
# --------------------------------------------

# Task:
# 1. Create a variable for your name
# 2. Create your age
# 3. Create a list of 3 favorite foods
# 4. Print all of them

student_name = "Your Name"
student_age = 18
favorite_foods = ["pizza", "burger", "ice cream"]

print("Student:", student_name)
print("Age:", student_age)
print("Favorite Foods:", favorite_foods)