def is_anagram(first, second):
    first_clean = "".join(first.lower().split())
    second_clean = "".join(second.lower().split())
    return sorted(first_clean) == sorted(second_clean)


def test_is_anagram():
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert not is_anagram("hello", "world")


if __name__ == "__main__":
    test_is_anagram()
    first_word = input("Enter first word: ")
    second_word = input("Enter second word: ")
    if is_anagram(first_word, second_word):
        print("They are anagrams")
    else:
        print("They are not anagrams")
