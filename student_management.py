# ============================================
# MINI PROJECT 🎓
# Student Management System
# ============================================

students = []


# Add student
def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")

    student = {
        "name": name,
        "age": age
    }

    students.append(student)
    print("✅ Student added!")


# View students
def view_students():
    if not students:
        print("No students found")
        return

    for i, student in enumerate(students):
        print(f"{i + 1}. Name: {student['name']}, Age: {student['age']}")


# Main menu
def menu():
    while True:
        print("\n--- Student Management ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice")


# Run program
menu()


# Task:
# 1. Create a string and use 3 methods
# 2. Create a list and modify it
# 3. Create a dictionary and update values

name = "minkhant"
print(name.upper())
print(name.replace("k", "K"))

my_list = [1, 2, 3]
my_list.append(4)
print(my_list)

my_dict = {"a": 1}
my_dict["b"] = 2
print(my_dict)