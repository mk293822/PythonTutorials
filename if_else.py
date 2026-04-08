# ============================================
# IF / ELSE STATEMENTS 🧠
# ============================================

# If statement checks conditions

age = 18

if age >= 18:
    print("You are an adult")
else:
    print("You are not an adult")


# --------------------------------------------
# ELIF (else if)
# --------------------------------------------

score = 75

if score >= 90:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
else:
    print("Grade: F")


# --------------------------------------------
# MULTIPLE CONDITIONS
# --------------------------------------------

is_student = True
has_id = True

if is_student and has_id:
    print("You can enter")
else:
    print("Access denied")


# --------------------------------------------
# EXERCISE
# --------------------------------------------

# Task:
# Check if number is positive, negative, or zero

number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")