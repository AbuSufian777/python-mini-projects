def find_gcd(first, second):
    if isinstance(first, bool) or isinstance(second, bool):
        raise ValueError("Numbers must be whole numbers")
    if not isinstance(first, int) or not isinstance(second, int):
        raise ValueError("Numbers must be whole numbers")
    if first == 0 and second == 0:
        raise ValueError("GCD of 0 and 0 is undefined")
    first = abs(first)
    second = abs(second)
    while second:
        first, second = second, first % second
    return first


def test_find_gcd():
    assert find_gcd(12, 18) == 6
    assert find_gcd(7, 5) == 1
    assert find_gcd(100, 25) == 25
    assert find_gcd(0, 9) == 9
    assert find_gcd(-12, 18) == 6
    for pair in ((0, 0), (12.5, 3), (True, 3)):
        try:
            find_gcd(pair[0], pair[1])
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_find_gcd()
    try:
        first_number = int(input("Enter first number: "))
        second_number = int(input("Enter second number: "))
    except ValueError:
        print("Error: Numbers must be whole numbers")
    else:
        try:
            print("GCD:", find_gcd(first_number, second_number))
        except ValueError as error:
            print("Error:", error)
