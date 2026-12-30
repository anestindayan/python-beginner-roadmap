"""
01 - Lists and Tuples
---------------------
Learn how to store ordered collections of data using mutable lists
and immutable tuples, including indexing, slicing, methods, and unpacking.
"""

# ==========================================
# 1. CREATING & ACCESSING LISTS
# ==========================================
# Lists are ordered, mutable (changeable), and allow duplicate values.
fruits = ["apple", "banana", "cherry", "mango", "orange"]

print("--- Accessing Lists ---")
print("Full list:", fruits)
print("First item:", fruits[0])       # Index starts at 0
print("Last item:", fruits[-1])       # Negative indexing starts from the end
print("Slice [1:4]:", fruits[1:4])    # Items at index 1, 2, 3
print("Every 2nd item:", fruits[::2]) # Step slicing


# ==========================================
# 2. MODIFYING LISTS
# ==========================================
print("\n--- Modifying Lists ---")
fruits[1] = "blueberry"               # Update an item by index
fruits.append("grape")                # Add to the end
fruits.insert(1, "kiwi")              # Insert at a specific index
print("After adding:", fruits)

fruits.remove("cherry")               # Remove by value (first match)
popped_item = fruits.pop()            # Remove and return the last item
print("After removing:", fruits)
print("Popped item:", popped_item)


# ==========================================
# 3. USEFUL LIST FUNCTIONS & METHODS
# ==========================================
numbers = [42, 7, 19, 3, 25]

print("\n--- List Operations ---")
print("Length:", len(numbers))
print("Min / Max:", min(numbers), "/", max(numbers))
print("Sum:", sum(numbers))
print("Is 19 in list?", 19 in numbers)

# sorted() returns a new sorted list; .sort() modifies the list in place
print("Sorted copy:", sorted(numbers))
numbers.sort(reverse=True)
print("Sorted in place (descending):", numbers)


# ==========================================
# 4. LIST COMPREHENSIONS (PYTHONIC STYLE)
# ==========================================
# A compact way to build a new list from an existing iterable.
squares = [n ** 2 for n in range(1, 6)]
evens = [n for n in range(1, 11) if n % 2 == 0]

print("\n--- List Comprehensions ---")
print("Squares (1-5):", squares)
print("Evens (1-10):", evens)


# ==========================================
# 5. CREATING & ACCESSING TUPLES
# ==========================================
# Tuples are ordered and allow duplicates, but they are IMMUTABLE (cannot be changed).
coordinates = (6.9271, 79.8612)
single_item = ("Python",)  # A trailing comma is required for a 1-element tuple

print("\n--- Tuples ---")
print("Coordinates:", coordinates)
print("Latitude:", coordinates[0])
print("Single-item tuple type:", type(single_item).__name__)

# Attempting coordinates[0] = 7.0 would raise a TypeError because tuples are immutable.


# ==========================================
# 6. TUPLE UNPACKING
# ==========================================
# Assign each element of a tuple directly to variables in one line.
lat, lon = coordinates
student = ("Alex", 20, "Computer Science")
name, age, major = student

print("\n--- Tuple Unpacking ---")
print(f"Lat: {lat}, Lon: {lon}")
print(f"{name} ({age}) is studying {major}.")

# Unpacking with * (rest of items)
first, *middle, last = (10, 20, 30, 40, 50)
print(f"First: {first}, Middle: {middle}, Last: {last}")


# ==========================================
# 7. CONVERTING BETWEEN LISTS & TUPLES
# ==========================================
# Convert a tuple to a list if you need to modify it, then convert back if needed.
colors_tuple = ("red", "green", "blue")
colors_list = list(colors_tuple)
colors_list.append("yellow")
updated_tuple = tuple(colors_list)

print("\n--- List <-> Tuple Conversion ---")
print("Updated tuple:", updated_tuple)