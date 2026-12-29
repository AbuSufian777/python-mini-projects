def fibonacci_series(count):
    if isinstance(count, bool) or not isinstance(count, int):
        raise ValueError("Count must be a whole number")
    if count < 0:
        raise ValueError("Count must not be negative")
    series = []
    first = 0
    second = 1
    for _ in range(count):
        series.append(first)
        first, second = second, first + second
    return series


def test_fibonacci_series():
    assert fibonacci_series(0) == []
    assert fibonacci_series(1) == [0]
    assert fibonacci_series(7) == [0, 1, 1, 2, 3, 5, 8]
    for bad in (-1, 2.5, True, "3"):
        try:
            fibonacci_series(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_fibonacci_series()
    terms = int(input("How many terms? "))
    print(fibonacci_series(terms))
