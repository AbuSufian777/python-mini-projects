def to_roman(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("Number must be a whole number")
    if number < 1 or number > 3999:
        raise ValueError("Number must be between 1 and 3999")
    values = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, symbol in values:
        while number >= value:
            result += symbol
            number -= value
    return result


def from_roman(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Roman numeral must be text")
    text = text.strip().upper()
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    if any(char not in values for char in text):
        raise ValueError("Invalid Roman numeral")
    total = 0
    for i, char in enumerate(text):
        value = values[char]
        if i + 1 < len(text) and value < values[text[i + 1]]:
            total -= value
        else:
            total += value
    if total < 1 or total > 3999 or to_roman(total) != text:
        raise ValueError("Invalid Roman numeral")
    return total


def test_to_roman():
    assert to_roman(1) == "I"
    assert to_roman(9) == "IX"
    assert to_roman(58) == "LVIII"
    assert to_roman(2026) == "MMXXVI"
    assert from_roman("MMXXVI") == 2026
    assert from_roman("ix") == 9
    for bad_text in ("IIII", "VX", "", None):
        try:
            from_roman(bad_text)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")
    for bad in (9.5, True, "9"):
        try:
            to_roman(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_to_roman()
    value = int(input("Enter a number: "))
    print(to_roman(value))
