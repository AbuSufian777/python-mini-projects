def shift_text(text, shift):
    if not isinstance(text, str):
        raise ValueError("Text must be a string.")
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise ValueError("Shift must be a whole number.")
    result = ""
    for char in text:
        if "A" <= char <= "Z":
            start = ord("A")
            result += chr((ord(char) - start + shift) % 26 + start)
        elif "a" <= char <= "z":
            start = ord("a")
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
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
        shift = -shift

    print("Result:", shift_text(text, shift))


if __name__ == "__main__":
    main()
