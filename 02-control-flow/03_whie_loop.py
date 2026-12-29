"""
03 - While Loops
----------------
Learn how to repeat code as long as a condition remains True,
use break and continue safely, validate user input, and avoid infinite loops.
"""

# ==========================================
# 1. BASIC while LOOP
# ==========================================
# Runs repeatedly while the condition is True.
# Always make sure the condition eventually becomes False!
count = 1

print("--- Basic Counting (1 to 5) ---")
while count <= 5:
    print(f"Count: {count}")
    count += 1  # Updating the counter prevents an infinite loop


# ==========================================
# 2. COUNTDOWN EXAMPLE
# ==========================================
timer = 5

print("\n--- Countdown ---")
while timer > 0:
    print(timer, end="... ")
    timer -= 1
print("Liftoff!")


# ==========================================
# 3. INFINITE LOOP WITH break (while True)
# ==========================================
# Common pattern when you want the loop to run at least once
# and stop only when a specific condition is met inside the body.
print("\n--- while True + break ---")
while True:
    command = input("Type 'quit' to exit: ").strip().lower()
    if command == "quit":
        print("Exiting loop.")
        break
    print(f"You typed: {command}")


# ==========================================
# 4. USING continue SAFELY
# ==========================================
# Be careful: always update the counter BEFORE 'continue',
# otherwise the counter never changes and causes an infinite loop.
num = 0

print("\n--- Skipping Even Numbers ---")
while num < 10:
    num += 1
    if num % 2 == 0:
        continue  # Skip even numbers
    print(num, end=" ")
print()


# ==========================================
# 5. while ... else
# ==========================================
# The 'else' block runs ONLY if the loop ends normally (condition becomes False),
# NOT if it was exited early with 'break'.
attempts = 3

print("\n--- while ... else ---")
while attempts > 0:
    print(f"Attempts left: {attempts}")
    attempts -= 1
else:
    print("Loop finished normally: no attempts remaining.")


# ==========================================
# 6. INPUT VALIDATION LOOP
# ==========================================
# A classic real-world use of while loops: keep asking until valid data is given.
print("\n--- Input Validation ---")
age = int(input("Enter your age (1-120): "))

while age < 1 or age > 120:
    print("Invalid age. Please try again.")
    age = int(input("Enter your age (1-120): "))

print(f"Accepted age: {age}")


# ==========================================
# 7. INTERACTIVE MINI-EXERCISE: SECRET NUMBER
# ==========================================
secret_number = 7
guess = None
tries = 0

print("\n--- Guess the Secret Number (1-10) ---")
while guess != secret_number:
    guess = int(input("Your guess: "))
    tries += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")

print(f"Correct! You guessed it in {tries} tries.")