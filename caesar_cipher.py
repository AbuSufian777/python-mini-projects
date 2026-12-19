# Caesar cipher: shift each letter forward or backward in the alphabet

def shift_text(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            # Keep upper and lower case letters separate
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char  # spaces and punctuation stay the same
    return result


def main():
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()
    if choice not in ("e", "d"):
        print("Please choose 'e' or 'd'.")
        return

    text = input("Enter your text: ")
    if not text:
        print("Text cannot be empty.")
        return

    try:
        shift = int(input("Enter the shift number (1-25): "))
    except ValueError:
        print("Shift must be a whole number.")
        return

    if not 1 <= shift <= 25:
        print("Shift must be between 1 and 25.")
        return

    if choice == "d":
        shift = -shift  # decrypting is just shifting the other way

    print("Result:", shift_text(text, shift))


if __name__ == "__main__":
    main()
