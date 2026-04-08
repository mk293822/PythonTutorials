# ============================================
# TYPE CONVERSION 🔄
# ============================================

# Type conversion = changing one data type to another

# --------------------------------------------
# 1. STRING TO INTEGER
# --------------------------------------------

num_str = "10"
num_int = int(num_str)

print(num_int)        # 10
print(type(num_int))  # <class 'int'>


# --------------------------------------------
# 2. INTEGER TO STRING
# --------------------------------------------

age = 25
age_str = str(age)

print(age_str)        # "25"
print(type(age_str))  # <class 'str'>


# --------------------------------------------
# 3. INTEGER TO FLOAT
# --------------------------------------------

x = 10
y = float(x)

print(y)              # 10.0
print(type(y))        # <class 'float'>


# --------------------------------------------
# 4. FLOAT TO INTEGER
# --------------------------------------------

price = 9.99
price_int = int(price)

print(price_int)      # 9 (decimal removed!)
print(type(price_int))


# --------------------------------------------
# 5. STRING TO FLOAT
# --------------------------------------------

num = "5.5"
num_float = float(num)

print(num_float)      # 5.5


# --------------------------------------------
# 6. BOOLEAN CONVERSION
# --------------------------------------------

print(bool(1))        # True
print(bool(0))        # False
print(bool(""))       # False
print(bool("Hello"))  # True


# --------------------------------------------
# 7. USER INPUT (IMPORTANT ⚠️)
# --------------------------------------------

# input() is ALWAYS string

num1 = input("Enter number: ")
num2 = input("Enter number: ")

# Wrong ❌ (string concatenation)
print(num1 + num2)

# Correct ✅
print(int(num1) + int(num2))


# --------------------------------------------
# 8. PRACTICAL EXAMPLE
# --------------------------------------------

# Calculate total price

price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity
print("Total:", total)


# --------------------------------------------
# 9. SAFE CONVERSION (TRY/EXCEPT)
# --------------------------------------------

user_input = input("Enter a number: ")

try:
    number = int(user_input)
    print("Valid number:", number)
except:
    print("Invalid input!")


# --------------------------------------------
# 10. MINI EXERCISE
# --------------------------------------------

# Task:
# 1. Take age as input
# 2. Convert to int
# 3. Add 10 years
# 4. Print result

age = input("Enter your age: ")
age = int(age)

print("Your age after 10 years:", age + 10)