def is_palindrome(text):
    if not isinstance(text, str):
        return False
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    if not cleaned:
        return False
    return cleaned == cleaned[::-1]


def test_is_palindrome():
    assert is_palindrome("Madam")
    assert is_palindrome("Never odd or even")
    assert not is_palindrome("python")
    assert is_palindrome("121")
    assert not is_palindrome("")
    assert not is_palindrome("!!!")
    assert not is_palindrome(121)
    assert not is_palindrome(None)


if __name__ == "__main__":
    test_is_palindrome()
    value = input("Enter a word or sentence: ")
    if is_palindrome(value):
        print("It is a palindrome")
    else:
        print("It is not a palindrome")
