MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.",
    "!": "-.-.--", "/": "-..-.", "(": "-.--.", ")": "-.--.-",
    "&": ".-...", ":": "---...", ";": "-.-.-.", "=": "-...-",
    "+": ".-.-.", "-": "-....-", "_": "..--.-", '"': ".-..-.",
    "$": "...-..-", "@": ".--.-.",
}


def text_to_morse(text):
    if not isinstance(text, str):
        raise ValueError("Text cannot be empty.")
    words = text.upper().split()
    if not words:
        raise ValueError("Text cannot be empty.")
    morse_words = []
    for word in words:
        codes = []
        for char in word:
            if char not in MORSE:
                raise ValueError(f"Character not supported: {char}")
            codes.append(MORSE[char])
        morse_words.append(" ".join(codes))
    return " / ".join(morse_words)


REVERSE_MORSE = {code: char for char, code in MORSE.items()}


def morse_to_text(morse):
    if not isinstance(morse, str) or not morse.strip():
        raise ValueError("Morse code cannot be empty.")
    words = []
    for word in morse.strip().split("/"):
        if not word.split():
            raise ValueError("Morse code cannot have an empty word.")
        letters = []
        for code in word.split():
            if code not in REVERSE_MORSE:
                raise ValueError(f"Unknown Morse code: {code}")
            letters.append(REVERSE_MORSE[code])
        if letters:
            words.append("".join(letters))
    if not words:
        raise ValueError("Morse code cannot be empty.")
    return " ".join(words)


def main():
    text = input("Enter text: ")
    try:
        print("Morse:", text_to_morse(text))
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
