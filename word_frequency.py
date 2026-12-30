stop_words = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else",
    "is", "am", "are", "was", "were", "be", "been", "being",
    "in", "on", "at", "to", "for", "of", "with", "by", "from",
    "it", "its", "this", "that", "these", "those",
    "i", "you", "he", "she", "we", "they", "my", "your", "his", "her", "our", "their",
    "as", "not", "no", "yes", "so", "too", "very", "can", "will", "just"
}


def clean_text(text):
    cleaned = ""
    for ch in text.lower():
        if ch.isalpha() or ch.isspace():
            cleaned += ch
        else:
            cleaned += " "
    return cleaned


def count_words(text, remove_stop_words=False):
    cleaned = clean_text(text)
    words = cleaned.split()
    counts = {}
    for word in words:
        if remove_stop_words and word in stop_words:
            continue
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def top_words(text, limit=5, remove_stop_words=False):
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise ValueError("Limit must be a positive whole number.")
    if limit <= 0:
        return []
    counts = count_words(text, remove_stop_words)
    items = list(counts.items())
    items.sort(key=lambda item: (-item[1], item[0]))
    return items[:limit]


def show_top_words(text, limit=5, remove_stop_words=False):
    result = top_words(text, limit, remove_stop_words)
    if not result:
        print("No words found.")
        return
    for word, count in result:
        print(word + " : " + str(count))


def main():
    text = input("Enter your text: ")
    choice = input("Remove stop words? (y/n): ").strip().lower()
    remove = choice == "y" or choice == "yes"
    limit_text = input("How many top words? ").strip()
    if limit_text.isdigit():
        limit = int(limit_text)
    else:
        limit = 5
    show_top_words(text, limit, remove)


if __name__ == "__main__":
    main()
