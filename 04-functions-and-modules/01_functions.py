"""
01 - Functions
--------------
Learn how to write reusable blocks of code using def, pass parameters,
return single or multiple values, use default and keyword arguments,
and write clean docstrings and lambda functions.
"""

# ==========================================
# 1. DEFINING & CALLING A FUNCTION
# ==========================================
# Functions help you avoid repeating the same code in multiple places.
def greet():
    print("Hello! Welcome to Python functions.")

print("--- Basic Function ---")
greet()


# ==========================================
# 2. PARAMETERS & ARGUMENTS
# ==========================================
# 'name' is a parameter (placeholder); "Alex" is the argument (actual value).
def greet_user(name):
    print(f"Hello, {name}!")

print("\n--- Parameters & Arguments ---")
greet_user("Alex")
greet_user("Sam")


# ==========================================
# 3. RETURNING VALUES
# ==========================================
# Use 'return' to send a result back to the caller so it can be stored or reused.
def add(a, b):
    return a + b

print("\n--- Returning Values ---")
total = add(10, 25)
print("10 + 25 =", total)

# Returning multiple values (Python packs them into a tuple automatically)
def get_min_max(numbers):
    return min(numbers), max(numbers)

low, high = get_min_max([14, 3, 29, 8, 42])
print(f"Min: {low}, Max: {high}")


# ==========================================
# 4. DEFAULT PARAMETER VALUES
# ==========================================
# If the caller skips an argument, Python uses the default value.
def power(base, exponent=2):
    return base ** exponent

print("\n--- Default Parameters ---")
print("5 squared (default):", power(5))
print("2 cubed (custom):   ", power(2, 3))


# ==========================================
# 5. KEYWORD ARGUMENTS
# ==========================================
# Naming arguments makes calls easier to read and lets you pass them in any order.
def create_profile(username, role="Member", active=True):
    status = "Active" if active else "Inactive"
    return f"{username} | Role: {role} | Status: {status}"

print("\n--- Keyword Arguments ---")
print(create_profile("alex_dev"))
print(create_profile(role="Admin", username="sam_ops", active=False))


# ==========================================
# 6. DOCSTRINGS & TYPE HINTS (GOOD PRACTICE)
# ==========================================
# Type hints document expected input/output types; docstrings explain what the function does.
def calculate_discount(price: float, percent: float) -> float:
    """Return the final price after applying a percentage discount."""
    discount_amount = price * (percent / 100)
    return round(price - discount_amount, 2)

print("\n--- Docstrings & Type Hints ---")
print("Final price ($120, 15% off):", calculate_discount(120.0, 15.0))
print("Docstring:", calculate_discount.__doc__)


# ==========================================
# 7. LAMBDA (ONE-LINE) FUNCTIONS
# ==========================================
# Small, anonymous functions useful for quick operations like sorting.
double = lambda x: x * 2
students = [("Alice", 88), ("Bob", 95), ("Charlie", 79)]
sorted_by_score = sorted(students, key=lambda item: item[1], reverse=True)

print("\n--- Lambda Functions ---")
print("Double 7:", double(7))
print("Sorted by score:", sorted_by_score)