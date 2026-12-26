def is_armstrong(number):
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == number


def test_is_armstrong():
    assert is_armstrong(153)
    assert is_armstrong(9474)
    assert is_armstrong(9)
    assert not is_armstrong(100)
    assert not is_armstrong(154)


if __name__ == "__main__":
    test_is_armstrong()
    value = int(input("Enter a number: "))
    if is_armstrong(value):
        print(value, "is an Armstrong number")
    else:
        print(value, "is not an Armstrong number")
