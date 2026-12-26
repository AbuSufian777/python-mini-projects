def fibonacci_series(count):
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


if __name__ == "__main__":
    test_fibonacci_series()
    terms = int(input("How many terms? "))
    print(fibonacci_series(terms))
