# ============================================
# PYTHON CALCULATIONS 🔢
# ============================================

# --------------------------------------------
# 1. BASIC OPERATORS
# --------------------------------------------

a = 10
b = 3

print(a + b)   # Addition → 13
print(a - b)   # Subtraction → 7
print(a * b)   # Multiplication → 30
print(a / b)   # Division → 3.33
print(a // b)  # Floor division → 3
print(a % b)   # Modulus (remainder) → 1
print(a ** b)  # Power → 1000


# --------------------------------------------
# 2. ORDER OF OPERATIONS (BODMAS)
# --------------------------------------------

result = 10 + 2 * 5
print(result)  # 20 (not 60!)

result2 = (10 + 2) * 5
print(result2)  # 60


# --------------------------------------------
# 3. USING VARIABLES
# --------------------------------------------

price = 100
quantity = 3

total = price * quantity
print("Total:", total)


# --------------------------------------------
# 4. USER INPUT CALCULATIONS
# --------------------------------------------

# Convert input to int
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Multiply:", num1 * num2)


# --------------------------------------------
# 5. FLOAT CALCULATIONS
# --------------------------------------------

x = 5.5
y = 2.2

print(x + y)
print(x * y)


# --------------------------------------------
# 6. MATH FUNCTIONS
# --------------------------------------------

import math

print(math.sqrt(16))   # square root → 4
print(math.ceil(4.2))  # round up → 5
print(math.floor(4.8)) # round down → 4


# --------------------------------------------
# 7. ROUNDING
# --------------------------------------------

num = 3.14159
print(round(num, 2))  # 3.14


# --------------------------------------------
# 8. MINI EXERCISES
# --------------------------------------------

# 1. Area of rectangle
length = 5
width = 3
area = length * width
print("Area:", area)

# 2. Simple interest
# formula: (P * R * T) / 100
P = 1000
R = 5
T = 2

interest = (P * R * T) / 100
print("Interest:", interest)

# 3. Even or odd
number = 7

if number % 2 == 0:
    print("Even")
else:
    print("Odd")