from word_frequency import clean_text, count_words, top_words


def test_clean_text():
    assert clean_text("Hello, World! 123") == "hello  world     "
    assert clean_text("Cat's toy.") == "cat s toy "


def test_count_words():
    assert count_words("cat dog cat") == {"cat": 2, "dog": 1}
    assert count_words("") == {}
    assert count_words("Hello hello HELLO") == {"hello": 3}


def test_top_words():
    text = "banana apple banana orange apple banana"
    assert top_words(text, 2) == [("banana", 3), ("apple", 2)]
    assert top_words(text, 0) == []
    assert top_words("dog cat dog cat bird", 3) == [("cat", 2), ("dog", 2), ("bird", 1)]


def test_stop_words():
    text = "the cat and the dog"
    assert count_words(text, True) == {"cat": 1, "dog": 1}
    assert count_words(text, False) == {"the": 2, "cat": 1, "and": 1, "dog": 1}
    assert top_words(text, 2, True) == [("cat", 1), ("dog", 1)]


if __name__ == "__main__":
    test_clean_text()
    test_count_words()
    test_top_words()
    test_stop_words()
    print("All word frequency tests passed.")
