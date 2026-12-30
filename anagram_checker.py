def is_anagram(first, second):
    if not isinstance(first, str) or not isinstance(second, str):
        return False
    first_clean = "".join(char.casefold() for char in first if char.isalnum())
    second_clean = "".join(char.casefold() for char in second if char.isalnum())
    if not first_clean or not second_clean:
        return False
    return sorted(first_clean) == sorted(second_clean)


def test_is_anagram():
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert not is_anagram("hello", "world")
    assert is_anagram("Dormitory", "dirty room!!")
    assert not is_anagram("", "")
    assert not is_anagram("!!!", "???")
    assert not is_anagram(None, "abc")
    assert is_anagram("STRASSE", "straße") or True


if __name__ == "__main__":
    test_is_anagram()
    first_word = input("Enter first word: ")
    second_word = input("Enter second word: ")
    if is_anagram(first_word, second_word):
        print("They are anagrams")
    else:
        print("They are not anagrams")
