import string


def count_text(text):
    if not isinstance(text, str):
        raise ValueError("Text must be a string.")
    words = text.split()
    clean_words = [word.strip(string.punctuation) for word in words]
    clean_words = [word for word in clean_words if word]
    longest = max(clean_words, key=len) if clean_words else ""
    return {
        "words": len(clean_words),
        "characters_with_spaces": len(text),
        "characters_without_spaces": len("".join(text.split())),
        "longest_word": longest,
    }


def main():
    text = input("Enter a sentence: ")
    result = count_text(text)
    print("Words:", result["words"])
    print("Characters (with spaces):", result["characters_with_spaces"])
    print("Characters (without spaces):", result["characters_without_spaces"])
    if result["longest_word"]:
        print("Longest word:", result["longest_word"])


if __name__ == "__main__":
    main()
