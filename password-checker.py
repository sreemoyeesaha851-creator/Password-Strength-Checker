
import math
import re
import getpass

COMMON_PASSWORDS = {
    "password", "123456", "12345678",
    "qwerty", "admin", "password123",
    "letmein", "welcome", "abc123"
}

def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 32

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def check_password(password):
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.append("Avoid common passwords.")

    entropy = calculate_entropy(password)

    if score <= 2:
        strength = "Weak"
    elif score <= 3:
        strength = "Moderate"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Exceptional"

    print("\n--- PASSWORD STRENGTH REPORT ---")
    print("Length:", len(password))
    print("Entropy:", round(entropy, 2), "bits")
    print("Strength:", strength)

    if suggestions:
        print("\nSuggestions:")
        for item in suggestions:
            print("-", item)
    else:
        print("Your password meets all checks!")


def main():
    print("PASSWORD STRENGTH CHECKER")
    password = getpass.getpass("Enter a sample password: ")

    if password:
        check_password(password)
    else:
        print("Please enter a password.")


if __name__ == "__main__":
    main()
