"""
02 - Input and Output
---------------------
Learn how to display formatted output with print()
and collect user input with input() in Python.
"""

# ==========================================
# 1. BASIC OUTPUT WITH print()
# ==========================================
print("--- Basic Output ---")
print("Hello, Python!")
print("Name:", "Alex", "| Age:", 20)  # Multiple values separated by spaces

# Customizing separator (sep) and line ending (end)
print("2026", "12", "26", sep="-")    # Output: 2026-12-26
print("Loading", end="... ")          # Stays on the same line
print("Done!")


# ==========================================
# 2. ESCAPE CHARACTERS
# ==========================================
# Special characters inside strings start with a backslash (\).
print("\n--- Escape Characters ---")
print("Line 1\nLine 2")               # \n = new line
print("Item:\tLaptop")                # \t = tab space
print("She said, \"Python is fun!\"") # \" = literal double quote


# ==========================================
# 3. STRING FORMATTING (f-strings)
# ==========================================
# f-strings (formatted string literals) are the cleanest way to format output.
item = "Coffee"
price = 4.5
quantity = 3
total = price * quantity

print("\n--- f-string Formatting ---")
print(f"Item: {item} | Qty: {quantity}")
print(f"Total: ${total:.2f}")         # .2f formats to 2 decimal places
print(f"Padded number: {quantity:03}")  # Pads with leading zeros -> 003


# ==========================================
# 4. GETTING USER INPUT WITH input()
# ==========================================
# input() pauses the program, waits for the user to type, and ALWAYS returns a str.
print("\n--- User Input ---")
user_name = input("Enter your name: ")
print(f"Welcome, {user_name}!")


# ==========================================
# 5. NUMERIC INPUT (TYPE CONVERSION)
# ==========================================
# Wrap input() with int() or float() when you need to do math.
# Note: Typing non-numeric text here will raise a ValueError (handled in 05-files-and-errors).
print("\n--- Numeric Input ---")
age = int(input("Enter your age: "))
height_m = float(input("Enter your height in meters (e.g., 1.75): "))

print(f"Next year you will be {age + 1}.")
print(f"Your height is {height_m * 100:.1f} cm.")


# ==========================================
# 6. QUICK MINI-EXERCISE: RECEIPT SUMMARY
# ==========================================
print("\n--- Mini Receipt ---")
product = input("Product name: ")
unit_price = float(input("Unit price: "))
units = int(input("Quantity: "))

grand_total = unit_price * units
print(f"\nReceipt for {user_name}:")
print(f"{units}x {product} @ ${unit_price:.2f} = ${grand_total:.2f}")