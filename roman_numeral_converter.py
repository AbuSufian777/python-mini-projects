def to_roman(number):
    if number < 1 or number > 3999:
        raise ValueError("Number must be between 1 and 3999")
    values = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, symbol in values:
        while number >= value:
            result += symbol
            number -= value
    return result


def test_to_roman():
    assert to_roman(1) == "I"
    assert to_roman(9) == "IX"
    assert to_roman(58) == "LVIII"
    assert to_roman(2026) == "MMXXVI"


if __name__ == "__main__":
    test_to_roman()
    value = int(input("Enter a number: "))
    print(to_roman(value))
