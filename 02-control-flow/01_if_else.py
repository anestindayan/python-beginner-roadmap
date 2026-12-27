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