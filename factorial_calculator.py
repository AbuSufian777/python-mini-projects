def factorial(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("Number must be a whole number")
    if number < 0:
        raise ValueError("Number must not be negative")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(7) == 5040
    for bad in (-1, 5.5, True, "5"):
        try:
            factorial(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_factorial()
    value = int(input("Enter a number: "))
    print("Factorial:", factorial(value))
