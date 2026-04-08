# ============================================
# PYTHON CLASSES FULL TUTORIAL 🏗️
# ============================================

# A class is a blueprint for creating objects

# --------------------------------------------
# 1. SIMPLE CLASS
# --------------------------------------------

class Person:
    pass

p1 = Person()
print("Empty object:", p1)


# --------------------------------------------
# 2. CLASS WITH ATTRIBUTES (CONSTRUCTOR)
# --------------------------------------------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 25)
print("Name:", p1.name)
print("Age:", p1.age)


# --------------------------------------------
# 3. METHODS (FUNCTION INSIDE CLASS)
# --------------------------------------------

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello, my name is", self.name)

p2 = Person("Alice")
p2.greet()


# --------------------------------------------
# 4. MODIFY OBJECT DATA
# --------------------------------------------

p2.name = "Bob"
print("Updated name:", p2.name)


# --------------------------------------------
# 5. DELETE PROPERTY
# --------------------------------------------

del p2.name
# print(p2.name)  # ❌ Error


# --------------------------------------------
# 6. DEFAULT VALUES
# --------------------------------------------

class Person:
    def __init__(self, name="Guest"):
        self.name = name

p3 = Person()
print("Default name:", p3.name)


# --------------------------------------------
# 7. REAL EXAMPLE: STUDENT CLASS
# --------------------------------------------

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

    def is_pass(self):
        if self.marks >= 50:
            return "Pass"
        else:
            return "Fail"

s1 = Student("Minkhant", 80)
s2 = Student("John", 40)

s1.display()
print("Result:", s1.is_pass())

s2.display()
print("Result:", s2.is_pass())


# --------------------------------------------
# 8. MULTIPLE OBJECTS
# --------------------------------------------

students = [
    Student("Alice", 60),
    Student("Bob", 30),
    Student("Charlie", 90)
]

for s in students:
    s.display()
    print("Result:", s.is_pass())


# --------------------------------------------
# 9. MINI PROJECT: CAR CLASS
# --------------------------------------------

class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_info(self):
        print(f"Brand: {self.brand}, Price: {self.price}")

    def is_expensive(self):
        if self.price > 30000:
            return "Expensive"
        else:
            return "Affordable"

c1 = Car("Toyota", 20000)
c2 = Car("BMW", 50000)

c1.show_info()
print(c1.is_expensive())

c2.show_info()
print(c2.is_expensive())


# --------------------------------------------
# 10. FINAL EXERCISE
# --------------------------------------------

# Task:
# Create a class "BankAccount"
# - owner
# - balance
# Methods:
# - deposit(amount)
# - withdraw(amount)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdraw:", amount)
        else:
            print("Not enough balance")

    def show_balance(self):
        print("Balance:", self.balance)


acc = BankAccount("Minkhant", 1000)

acc.deposit(500)
acc.withdraw(300)
acc.show_balance()