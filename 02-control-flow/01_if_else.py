"""
01 - Conditional Statements (if / elif / else)
----------------------------------------------
Learn how to make decisions in Python using if, elif, else,
nested conditions, and ternary expressions.
"""

# ==========================================
# 1. BASIC if / else
# ==========================================
age = 20

print("--- Basic if / else ---")
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")


# ==========================================
# 2. if / elif / else CHAIN
# ==========================================
# Python checks conditions from top to bottom and runs ONLY the first True block.
marks = 82

print("\n--- Grade Calculator ---")
if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 65:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "F"

print(f"Marks: {marks} -> Grade: {grade}")


# ==========================================
# 3. COMBINING CONDITIONS (and / or / not)
# ==========================================
has_license = True
has_car = False

print("\n--- Combined Conditions ---")
if has_license and has_car:
    print("You can drive your own car.")
elif has_license and not has_car:
    print("You can rent a car.")
else:
    print("You need a license first.")


# ==========================================
# 4. NESTED if STATEMENTS
# ==========================================
# Placing an if statement inside another if block.
is_member = True
purchase_amount = 120

print("\n--- Nested Conditions ---")
if is_member:
    if purchase_amount >= 100:
        print("Discount applied: 20% off!")
    else:
        print("Discount applied: 10% off!")
else:
    print("Sign up for membership to get discounts.")


# ==========================================
# 5. TERNARY (ONE-LINE) EXPRESSION
# ==========================================
# Syntax: value_if_true if condition else value_if_false
temperature = 31
weather = "Hot" if temperature >= 30 else "Mild"

print("\n--- Ternary Expression ---")
print(f"{temperature}°C is considered {weather}.")


# ==========================================
# 6. TRUTHY AND FALSY VALUES IN CONDITIONS
# ==========================================
# Empty strings, 0, None, and empty collections evaluate to False.
username = ""

print("\n--- Truthy / Falsy Check ---")
if username:
    print(f"Welcome back, {username}!")
else:
    print("Username cannot be empty.")
    
    # ==========================================
# 7. CHAINED COMPARISONS (PYTHONIC STYLE)
# ==========================================
# Instead of: if score >= 50 and score <= 100:
score = 78

print("\n--- Chained Comparisons ---")
if 50 <= score <= 100:
    print(f"Score {score} is a valid passing mark.")
else:
    print(f"Score {score} is out of the passing range.")


# ==========================================
# 8. THE pass STATEMENT (PLACEHOLDER)
# ==========================================
# Use 'pass' when a block is required by syntax, but you plan to write the code later.
is_admin = True

print("\n--- pass Statement ---")
if is_admin:
    pass  # TODO: Add admin dashboard logic later
print("Program continues without any IndentationError.")


# ==========================================
# 9. match / case STATEMENT (PYTHON 3.10+)
# ==========================================
# A cleaner alternative to long if/elif chains when checking one variable
# against multiple exact values.
command = "start"

print("\n--- match / case ---")
match command:
    case "start":
        print("System starting...")
    case "stop":
        print("System shutting down...")
    case "restart":
        print("System restarting...")
    case _:  # Wildcard (acts like 'else')
        print(f"Unknown command: '{command}'")


# ==========================================
# 10. INTERACTIVE MINI-EXERCISE: NUMBER CHECKER
# ==========================================
print("\n--- Number Checker ---")
number = int(input("Enter any whole number: "))

if number > 0:
    sign = "positive"
elif number < 0:
    sign = "negative"
else:
    sign = "zero"

parity = "even" if number % 2 == 0 else "odd"

print(f"{number} is {sign} and {parity}.")