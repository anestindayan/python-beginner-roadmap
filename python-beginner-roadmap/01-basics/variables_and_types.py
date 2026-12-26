"""
01 - Variables and Data Types
-----------------------------
Learn how to store data in variables, check their types,
and convert between different data types in Python.
"""

# ==========================================
# 1. CREATING VARIABLES
# ==========================================
# Variables store values in memory. Python uses snake_case by convention.
name = "Alex"          # str (text)
age = 20               # int (whole number)
gpa = 3.85             # float (decimal number)
is_student = True      # bool (True or False)
middle_name = None     # NoneType (represents "no value")

print("--- Basic Variables ---")
print("Name:", name)
print("Age:", age)
print("GPA:", gpa)
print("Is Student:", is_student)
print("Middle Name:", middle_name)


# ==========================================
# 2. CHECKING DATA TYPES
# ==========================================
# Use type() to see what kind of data a variable holds.
print("\n--- Checking Types ---")
print(type(name))         # <class 'str'>
print(type(age))          # <class 'int'>
print(type(gpa))          # <class 'float'>
print(type(is_student))   # <class 'bool'>
print(type(middle_name))  # <class 'NoneType'>


# ==========================================
# 3. DYNAMIC TYPING (REASSIGNMENT)
# ==========================================
# Python variables can change both their value and their type.
score = 100
print("\n--- Dynamic Typing ---")
print(f"Initial score: {score} ({type(score).__name__})")

score = "A+"
print(f"Updated score: {score} ({type(score).__name__})")


# ==========================================
# 4. MULTIPLE ASSIGNMENT
# ==========================================
# Assign multiple variables in one line.
x, y, z = 10, 20, 30
a = b = c = 0  # Same value for multiple variables

print("\n--- Multiple Assignment ---")
print(f"x={x}, y={y}, z={z}")
print(f"a={a}, b={b}, c={c}")


# ==========================================
# 5. TYPE CASTING (CONVERSION)
# ==========================================
# Convert one data type into another using int(), float(), str(), bool().
num_text = "42"
num_int = int(num_text)        # "42" -> 42
num_float = float(num_int)     # 42   -> 42.0
back_to_str = str(num_float)   # 42.0 -> "42.0"

print("\n--- Type Casting ---")
print(f"String '{num_text}' + 8 as int: {num_int + 8}")
print(f"Float version: {num_float}")
print(f"Back to string: '{back_to_str}' ({type(back_to_str).__name__})")

# Boolean conversion: 0, 0.0, "", and None are False; almost everything else is True.
print(f"bool(0) -> {bool(0)}")
print(f"bool(1) -> {bool(1)}")
print(f"bool('') -> {bool('')}")
print(f"bool('Python') -> {bool('Python')}")


# ==========================================
# 6. CONSTANTS (CONVENTION)
# ==========================================
# Python doesn't have strict constants, so ALL_CAPS signals "do not change this".
PI = 3.14159
MAX_USERS = 100

print("\n--- Constants ---")
print(f"PI = {PI}, MAX_USERS = {MAX_USERS}")