def find_gcd(first, second):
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


if __name__ == "__main__":
    test_find_gcd()
    first_number = int(input("Enter first number: "))
    second_number = int(input("Enter second number: "))
    print("GCD:", find_gcd(first_number, second_number))
