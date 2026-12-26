"""
03 - Operators
--------------
Learn how to perform calculations, compare values, combine
conditions, and understand operator precedence in Python.
"""

# ==========================================
# 1. ARITHMETIC OPERATORS
# ==========================================
a = 10
b = 3

print("--- Arithmetic Operators ---")
print(f"{a} + {b}  = {a + b}")    # Addition: 13
print(f"{a} - {b}  = {a - b}")    # Subtraction: 7
print(f"{a} * {b}  = {a * b}")    # Multiplication: 30
print(f"{a} / {b}  = {a / b:.2f}") # Division (always returns float): 3.33
print(f"{a} // {b} = {a // b}")   # Floor division (whole number): 3
print(f"{a} % {b}  = {a % b}")    # Modulus (remainder): 1
print(f"{a} ** {b} = {a ** b}")   # Exponentiation (power): 1000


# ==========================================
# 2. ASSIGNMENT OPERATORS
# ==========================================
# Shorthand ways to update a variable's value.
score = 50
print("\n--- Assignment Operators ---")
print(f"Start: {score}")
#arithmetic operators can be combined with assignment operators to simplify code. For example, instead of writing score = score + 10, you can use the shorthand score += 10. This makes the code cleaner and easier to read.
score += 10   # Same as: score = score + 10
print(f"After += 10: {score}")

score -= 5    # Same as: score = score - 5
print(f"After -= 5:  {score}")

score *= 2    # Same as: score = score * 2
print(f"After *= 2:  {score}")

score //= 3   # Same as: score = score // 3
print(f"After //= 3: {score}")


# ==========================================
# 3. COMPARISON OPERATORS
# ==========================================
# Always evaluate to a boolean: True or False.
x = 15
y = 20

print("\n--- Comparison Operators ---")
print(f"{x} == {y}: {x == y}")   # Equal to
print(f"{x} != {y}: {x != y}")   # Not equal to
print(f"{x} > {y}:  {x > y}")    # Greater than
print(f"{x} < {y}:  {x < y}")    # Less than
print(f"{x} >= 15:  {x >= 15}")  # Greater than or equal to
print(f"{x} <= 10:  {x <= 10}")  # Less than or equal to


# ==========================================
# 4. LOGICAL OPERATORS
# ==========================================
# Combine multiple boolean expressions: and, or, not.
has_ticket = True
has_id = False

print("\n--- Logical Operators ---")
print(f"has_ticket and has_id: {has_ticket and has_id}")  # True only if BOTH are True
print(f"has_ticket or has_id:  {has_ticket or has_id}")   # True if AT LEAST ONE is True
print(f"not has_id:            {not has_id}")             # Reverses the boolean


# ==========================================
# 5. MEMBERSHIP & IDENTITY OPERATORS
# ==========================================
# Membership: in, not in (checks if a value exists in a sequence)
# Identity: is, is not (checks if two variables point to the exact same object)
language = "Python"
result = None

print("\n--- Membership & Identity ---")
print(f"'Py' in '{language}':     {'Py' in language}")
print(f"'Java' not in '{language}': {'Java' not in language}")
print(f"result is None:          {result is None}")


# ==========================================
# 6. OPERATOR PRECEDENCE
# ==========================================
# Order of operations: () -> ** -> *, /, //, % -> +, -
print("\n--- Operator Precedence ---")
without_parens = 2 + 3 * 4       # Multiplication happens first -> 14
with_parens = (2 + 3) * 4        # Parentheses happen first -> 20

print(f"2 + 3 * 4   = {without_parens}")
print(f"(2 + 3) * 4 = {with_parens}")
