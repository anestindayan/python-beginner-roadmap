"""
03 - Sets
---------
Learn how to store unique, unordered items using Python sets,
modify them safely, and perform mathematical set operations.
"""

# ==========================================
# 1. CREATING SETS & REMOVING DUPLICATES
# ==========================================
# Sets are unordered, mutable, and automatically remove duplicate values.
numbers = {1, 2, 3, 3, 4, 4, 5}
empty_set = set()  # Note: {} creates an empty dictionary, NOT a set!

print("--- Creating Sets ---")
print("Unique numbers:", numbers)
print("Type of set():", type(empty_set).__name__)
print("Type of {}:", type({}).__name__)


# ==========================================
# 2. ADDING & REMOVING ITEMS
# ==========================================
skills = {"Python", "Git", "SQL"}

print("\n--- Modifying Sets ---")
skills.add("Linux")                       # Add a single item
skills.update(["Docker", "Python"])       # Add multiple items (duplicates ignored)
print("After adding:", skills)

skills.remove("SQL")                      # Removes item; raises KeyError if missing
skills.discard("Java")                    # Removes item safely; NO error if missing
print("After removing:", skills)


# ==========================================
# 3. FAST MEMBERSHIP TESTING
# ==========================================
# Checking 'in' on a set is much faster than checking a list for large collections.
print("\n--- Membership Testing ---")
print("Is 'Python' in skills?", "Python" in skills)
print("Is 'Ruby' in skills?", "Ruby" in skills)


# ==========================================
# 4. MATHEMATICAL SET OPERATIONS
# ==========================================
frontend = {"HTML", "CSS", "JavaScript", "TypeScript"}
backend = {"Python", "SQL", "JavaScript", "Docker"}

print("\n--- Set Operations ---")
print("Union (|):                ", frontend | backend)  # All unique items from both
print("Intersection (&):         ", frontend & backend)  # Items in BOTH sets
print("Difference (front - back):", frontend - backend)  # Only in frontend
print("Symmetric Difference (^): ", frontend ^ backend)  # In one or the other, NOT both


# ==========================================
# 5. SUBSETS, SUPERSETS & DISJOINT SETS
# ==========================================
basics = {"HTML", "CSS"}
databases = {"PostgreSQL", "MongoDB"}

print("\n--- Set Relationships ---")
print("Is basics a subset of frontend?", basics.issubset(frontend))
print("Is frontend a superset of basics?", frontend.issuperset(basics))
print("Are basics and databases disjoint (no overlap)?", basics.isdisjoint(databases))


# ==========================================
# 6. SET COMPREHENSIONS
# ==========================================
# Build a set of unique values in one line.
word = "programming"
unique_vowels = {char for char in word if char in "aeiou"}

print("\n--- Set Comprehensions ---")
print(f"Unique vowels in '{word}':", unique_vowels)


# ==========================================
# 7. PRACTICAL EXAMPLE: DEDUPLICATING A LIST
# ==========================================
raw_emails = [
    "alex@example.com",
    "sam@example.com",
    "alex@example.com",
    "jo@example.com",
    "sam@example.com",
]

unique_emails = sorted(set(raw_emails))  # Deduplicate and sort back into a list

print("\n--- Deduplicating a List ---")
print("Original count:", len(raw_emails))
print("Unique sorted emails:", unique_emails)
