"""
02 - Dictionaries
-----------------
Learn how to store and manipulate key-value pairs using Python dictionaries,
including safe lookups, updates, iteration, nested dictionaries, and comprehensions.
"""

# ==========================================
# 1. CREATING & ACCESSING DICTIONARIES
# ==========================================
# Dictionaries store data as key: value pairs. Keys must be unique and immutable.
student = {
    "name": "Alex",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.85,
}

print("--- Accessing Values ---")
print("Student:", student)
print("Name:", student["name"])

# Use .get() for safe lookups — returns None (or a default) instead of a KeyError
print("Major:", student.get("major"))
print("Minor:", student.get("minor", "Not declared"))


# ==========================================
# 2. ADDING, UPDATING & REMOVING ITEMS
# ==========================================
print("\n--- Modifying Dictionaries ---")
student["email"] = "alex@example.com"  # Add a new key-value pair
student["gpa"] = 3.92                  # Update an existing value
student.update({"age": 21, "year": 2}) # Update/add multiple pairs at once
print("Updated:", student)

removed_email = student.pop("email")   # Remove by key and return its value
del student["year"]                    # Delete by key
print("Removed email:", removed_email)
print("After removals:", student)


# ==========================================
# 3. CHECKING KEYS & VIEWING CONTENTS
# ==========================================
print("\n--- Keys, Values & Items ---")
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Is 'gpa' a key?", "gpa" in student)
print("Total keys:", len(student))


# ==========================================
# 4. LOOPING OVER A DICTIONARY
# ==========================================
print("\n--- Iterating Over a Dictionary ---")
for key, value in student.items():
    print(f"{key.capitalize()}: {value}")


# ==========================================
# 5. NESTED DICTIONARIES
# ==========================================
# Useful for structured records (similar to JSON data).
contacts = {
    "alice": {"phone": "555-0101", "city": "Colombo"},
    "bob": {"phone": "555-0102", "city": "Kandy"},
}

print("\n--- Nested Dictionaries ---")
print("Alice's phone:", contacts["alice"]["phone"])

for name, info in contacts.items():
    print(f"{name.title()} -> {info['phone']} ({info['city']})")


# ==========================================
# 6. DICTIONARY COMPREHENSIONS
# ==========================================
# Build a dictionary in one line from an iterable.
squares = {n: n ** 2 for n in range(1, 6)}
passed = {name: score for name, score in {"Alice": 88, "Bob": 45, "Sam": 72}.items() if score >= 50}

print("\n--- Dictionary Comprehensions ---")
print("Squares:", squares)
print("Passed:", passed)


# ==========================================
# 7. PRACTICAL EXAMPLE: WORD COUNTER
# ==========================================
sentence = "python is fun and python is powerful"
word_counts = {}

for word in sentence.split():
    word_counts[word] = word_counts.get(word, 0) + 1

print("\n--- Word Counter ---")
print(word_counts)