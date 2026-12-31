"""Word frequency counter.

Paste a paragraph (or read a .txt file) and see which words
appear most often. Punctuation is ignored and common stop
words like 'the' and 'and' can be skipped.
"""

import unicodedata
from collections import Counter
from pathlib import Path

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "of", "to", "in", "on",
    "is", "are", "was", "were", "it", "this", "that", "with", "for",
    "as", "at", "by", "be", "i", "you", "he", "she", "we", "they",
}


def count_words(text, skip_stop_words=True):
    if not isinstance(text, str):
        raise ValueError("Text must be a string.")
    words = []
    current = ""
    for char in text.lower():
        if char.isalpha() or (current and unicodedata.category(char).startswith("M")):
            current = current + char
        elif char == "'" and current:
            current = current + char
        else:
            if current.strip("'"):
                words.append(current.strip("'"))
            current = ""
    if current.strip("'"):
        words.append(current.strip("'"))
    if skip_stop_words:
        words = [word for word in words if word not in STOP_WORDS]
    return Counter(words)


def show_top_words(counter, limit=10):
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("Limit must be a positive whole number.")
    if not counter:
        print("No words found.")
        return

    total = sum(counter.values())
    print(f"\nTotal words counted: {total}")
    print(f"Unique words: {len(counter)}")
    print(f"\nTop {min(limit, len(counter))} words:")
    for word, count in counter.most_common(limit):
        bar = "#" * count
        print(f"  {word:<15} {count:>4}  {bar}")


def main():
    print("1. Type or paste text")
    print("2. Read from a .txt file")
    choice = input("Choose an option: ").strip()

    if choice == "2":
        path = Path(input("File path: ").strip())
        if not path.is_file():
            print("That file does not exist.")
            return
        text = path.read_text(encoding="utf-8", errors="ignore")
    else:
        text = input("Enter your text: ")

    skip = input("Skip common words like 'the' and 'and'? (y/n): ").strip().lower()
    show_top_words(count_words(text, skip_stop_words=(skip != "n")))


if __name__ == "__main__":
    main()
