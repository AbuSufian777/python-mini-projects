import math


def is_prime(number):
    if isinstance(number, bool) or not isinstance(number, int):
        return False
    if number < 2:
        return False
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


def test_is_prime():
    assert is_prime(2)
    assert is_prime(17)
    assert not is_prime(1)
    assert not is_prime(18)
    assert not is_prime(7.5)
    assert not is_prime(True)
    assert not is_prime("7")
    assert is_prime(1000003)
    assert not is_prime(1000003 * 1000033)


if __name__ == "__main__":
    test_is_prime()
    value = int(input("Enter a number: "))
    if is_prime(value):
        print(value, "is a prime number")
    else:
        print(value, "is not a prime number")
