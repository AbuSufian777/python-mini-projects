import string


def is_pangram(sentence):
    letters = set(sentence.lower())
    return set(string.ascii_lowercase).issubset(letters)


def main():
    sentence = input("Enter a sentence: ")
    if is_pangram(sentence):
        print("It is a pangram")
    else:
        print("It is not a pangram")


if __name__ == "__main__":
    main()
