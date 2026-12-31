"""Secure password generator.

Uses the `secrets` module instead of `random`, because
`random` is predictable and should not be used for passwords.
Every password is guaranteed to contain at least one lowercase
letter, one uppercase letter, one digit and one symbol.
"""

import secrets
import string


def generate_password(length=16):
    if isinstance(length, bool) or not isinstance(length, int):
        raise ValueError("Password length must be a whole number.")
    if length > 128:
        raise ValueError("Password should be at most 128 characters long.")
    if length < 8:
        raise ValueError("Password should be at least 8 characters long.")

    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+",
    ]
    all_chars = "".join(groups)

    # Pick one character from each group first, then fill the rest.
    chars = [secrets.choice(group) for group in groups]
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]

    # Shuffle so the guaranteed characters are not always at the start.
    # Fisher-Yates shuffle using secrets for the random positions.
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)


def main():
    try:
        length = int(input("Password length (minimum 8, Enter for 16): ") or 16)
        count = int(input("How many passwords? (Enter for 5): ") or 5)
    except ValueError:
        print("Please enter whole numbers.")
        return

    if count < 1 or count > 50:
        print("Please ask for between 1 and 50 passwords.")
        return

    try:
        for _ in range(count):
            print(generate_password(length))
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
