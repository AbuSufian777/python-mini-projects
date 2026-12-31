def is_armstrong(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("Number must be a whole number")
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = 0
    for digit in digits:
        total = total + int(digit) ** power
        if total > number:
            return False
    return total == number


def test_is_armstrong():
    assert is_armstrong(153)
    assert is_armstrong(9474)
    assert is_armstrong(9)
    assert not is_armstrong(100)
    assert not is_armstrong(154)
    assert not is_armstrong(-153)
    for bad in (153.0, True, "153"):
        try:
            is_armstrong(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_is_armstrong()
    try:
        value = int(input("Enter a number: "))
    except ValueError:
        print("Error: Number must be a whole number")
        raise SystemExit(1)
    if is_armstrong(value):
        print(value, "is an Armstrong number")
    else:
        print(value, "is not an Armstrong number")
