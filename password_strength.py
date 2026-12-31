import string


def check_password(password):
    if not isinstance(password, str):
        raise ValueError("Password must be text.")
    score = 0
    reasons = []

    if len(password) >= 8:
        score += 1
        reasons.append("At least 8 characters long")
    else:
        reasons.append("Too short (use at least 8 characters)")

    if any(char.isupper() for char in password):
        score += 1
        reasons.append("Contains an uppercase letter")
    else:
        reasons.append("Missing an uppercase letter")

    if any(char.islower() for char in password):
        score += 1
        reasons.append("Contains a lowercase letter")
    else:
        reasons.append("Missing a lowercase letter")

    if any(char.isdigit() for char in password):
        score += 1
        reasons.append("Contains a digit")
    else:
        reasons.append("Missing a digit")

    special_characters = string.punctuation
    if any(char in special_characters for char in password):
        score += 1
        reasons.append("Contains a special character")
    else:
        reasons.append("Missing a special character (like !, @, #)")

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, reasons


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")

    strength, reasons = check_password(password)

    print(f"\nPassword strength: {strength}")
    for reason in reasons:
        print(f"- {reason}")


if __name__ == "__main__":
    main()
