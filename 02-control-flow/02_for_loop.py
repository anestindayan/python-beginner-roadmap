"""
02 - For Loops
--------------
Learn how to repeat actions over sequences and ranges using
for loops, enumerate(), zip(), break, continue, and nested loops.
"""

# ==========================================
# 1. LOOPING OVER A SEQUENCE
# ==========================================
# A for loop iterates over each item in a list, string, tuple, etc.
languages = ["Python", "JavaScript", "C++", "Rust"]

print("--- Looping Over a List ---")
for lang in languages:
    print(f"Learning: {lang}")

print("\n--- Looping Over a String ---")
for char in "CODE":
    print(char, end=" ")
print()  # New line


# ==========================================
# 2. USING range()
# ==========================================
# range(stop)              -> 0 to stop - 1
# range(start, stop)       -> start to stop - 1
# range(start, stop, step) -> increments by step
print("\n--- Using range() ---")
print("0 to 4:", end=" ")
for i in range(5):
    print(i, end=" ")

print("\nEven numbers (2 to 10):", end=" ")
for i in range(2, 11, 2):
    print(i, end=" ")

print("\nCountdown (5 to 1):", end=" ")
for i in range(5, 0, -1):
    print(i, end=" ")
print()


# ==========================================
# 3. TRACKING INDEX WITH enumerate()
# ==========================================
# Cleaner than manually managing a counter variable.
tasks = ["Plan", "Code", "Test", "Push"]

print("\n--- enumerate() ---")
for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")


# ==========================================
# 4. LOOPING MULTIPLE LISTS WITH zip()
# ==========================================
# Pairs items from multiple sequences together.
names = ["Alice", "Bob", "Charlie"]
scores = [92, 85, 78]

print("\n--- zip() ---")
for name, score in zip(names, scores):
    print(f"{name}: {score}")


# ==========================================
# 5. break AND continue
# ==========================================
# break    -> exits the loop immediately
# continue -> skips the rest of the current iteration and moves to the next
print("\n--- break and continue ---")
for num in range(1, 10):
    if num == 3:
        continue  # Skip 3
    if num == 7:
        break     # Stop completely at 7
    print(num, end=" ")
print()


# ==========================================
# 6. for ... else
# ==========================================
# The 'else' block runs ONLY if the loop finishes normally (without hitting 'break').
numbers = [2, 4, 6, 8]
target = 5

print("\n--- for ... else ---")
for n in numbers:
    if n == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} was not found in the list.")


# ==========================================
# 7. NESTED for LOOPS
# ==========================================
# A loop inside another loop (useful for grids, tables, and patterns).
print("\n--- Nested Loop (Right Triangle) ---")
for row in range(1, 5):
    for col in range(row):
        print("*", end=" ")
    print()


# ==========================================
# 8. INTERACTIVE MINI-EXERCISE: MULTIPLICATION TABLE
# ==========================================
print("\n--- Multiplication Table ---")
number = int(input("Enter a number for its multiplication table: "))

for i in range(1, 13):
    print(f"{number} x {i:2} = {number * i}")