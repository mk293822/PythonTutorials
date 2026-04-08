# ============================================
# FUNCTIONS 📦
# ============================================

# Function definition
def greet():
    print("Hello Student!")

greet()


# --------------------------------------------
# FUNCTION WITH PARAMETERS
# --------------------------------------------

def greet_user(name):
    print("Hello", name)

greet_user("John")


# --------------------------------------------
# RETURN VALUES
# --------------------------------------------

def add(a, b):
    return a + b

result = add(5, 3)
print("Result:", result)


# --------------------------------------------
# DEFAULT PARAMETERS
# --------------------------------------------

def greet_with_default(name="Guest"):
    print("Hello", name)

greet_with_default()
greet_with_default("Alice")


# --------------------------------------------
# EXERCISE
# --------------------------------------------

# Create a function that returns square of number

def square(num):
    return num * num

print(square(4))