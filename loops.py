# ============================================
# LOOPS 🔁
# ============================================

# --------------------------------------------
# FOR LOOP
# --------------------------------------------

# Loop through list
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)


# Loop with range
for i in range(5):
    print("Number:", i)


# --------------------------------------------
# WHILE LOOP
# --------------------------------------------

count = 0

while count < 5:
    print("Count:", count)
    count += 1


# --------------------------------------------
# BREAK & CONTINUE
# --------------------------------------------

for i in range(10):
    if i == 5:
        break  # stop loop
    print(i)

for i in range(5):
    if i == 2:
        continue  # skip
    print(i)


# --------------------------------------------
# EXERCISE
# --------------------------------------------

# Print even numbers from 1 to 10

for i in range(1, 11):
    if i % 2 == 0:
        print(i)