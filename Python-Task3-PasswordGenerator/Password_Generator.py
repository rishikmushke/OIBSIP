import random
import string

def password_generator():
    print("\n===== RANDOM PASSWORD GENERATOR =====")

    while True:
        try:
            length = int(input("Enter password length (minimum 8): "))

            if length < 8:
                print("Password length must be at least 8.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    print("\nSelect character types:")
    print("1. Uppercase letters")
    print("2. Lowercase letters")
    print("3. Numbers")
    print("4. Symbols")

    while True:
        choices = input("Enter choices (e.g. 1 2 3 4): ").split()

        if len(choices) != len(set(choices)):
            print("Duplicate choices are not allowed.")
            continue

        if len(choices) < 2 or not all(c in "1234" for c in choices):
            print("Select at least two valid character types.")
            continue

        break

    characters = ""
    password = []

    if "1" in choices:
        characters += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))

    if "2" in choices:
        characters += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))

    if "3" in choices:
        characters += string.digits
        password.append(random.choice(string.digits))

    if "4" in choices:
        characters += string.punctuation
        password.append(random.choice(string.punctuation))

    remaining = length - len(password)

    password += random.choices(characters, k=remaining)

    random.shuffle(password)

    print("\nGenerated Password:", "".join(password))


while True:
    password_generator()

    again = input("\nGenerate another password? (yes/no): ").lower()

    if again != "yes":
        print("Thank you for using Password Generator!")
        break
