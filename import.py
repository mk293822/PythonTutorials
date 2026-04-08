# ============================================
# PYTHON IMPORTS 📦
# ============================================

# import = use code from another module or library

# --------------------------------------------
# 1. IMPORT STANDARD MODULE
# --------------------------------------------

import math  # built-in math module

print("Square root of 16:", math.sqrt(16))
print("Pi value:", math.pi)
print("Ceil of 4.2:", math.ceil(4.2))
print("Floor of 4.8:", math.floor(4.8))


# --------------------------------------------
# 2. IMPORT SPECIFIC FUNCTION
# --------------------------------------------

from math import sqrt, pi

print("Square root of 25:", sqrt(25))
print("Pi value:", pi)


# --------------------------------------------
# 3. IMPORT WITH ALIAS
# --------------------------------------------

import math as m

print("Square root of 36 using alias:", m.sqrt(36))


# --------------------------------------------
# 4. IMPORT RANDOM MODULE
# --------------------------------------------

import random

print("Random integer 1-10:", random.randint(1, 10))
print("Random choice from list:", random.choice(["apple", "banana", "cherry"]))


# --------------------------------------------
# 5. IMPORT DATETIME MODULE
# --------------------------------------------

import datetime

now = datetime.datetime.now()
print("Current date & time:", now)

today = datetime.date.today()
print("Today's date:", today)


# --------------------------------------------
# 6. IMPORT CUSTOM FILE (LOCAL MODULE)
# --------------------------------------------

# Suppose we have another file named helper.py:
# helper.py:
# def greet(name):
#     print(f"Hello {name}!")

# Then we can import it:
# from helper import greet
# greet("Minkhant")


# --------------------------------------------
# 7. EXERCISES FOR STUDENTS
# --------------------------------------------

# 1. Import math and calculate 10^3
import math
print("10^3 =", math.pow(10, 3))

# 2. Import random and pick random number from 50-100
import random
print("Random number 50-100:", random.randint(50, 100))

# 3. Import datetime and print current year
import datetime
print("Current year:", datetime.datetime.now().year)