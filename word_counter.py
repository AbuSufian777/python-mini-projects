# count words, characters and lines in a sentence

text = input("Enter a sentence: ")

words = text.split()
print("Words:", len(words))
print("Characters (with spaces):", len(text))
print("Characters (without spaces):", len(text.replace(" ", "")))

# longest word
if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
