import math


def simple_interest(principal, rate, years):
    for value in (principal, rate, years):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Values must be numbers")
        if not math.isfinite(value) or value < 0:
            raise ValueError("Values must not be negative")
    result = principal * rate * years / 100
    if not math.isfinite(result):
        raise ValueError("Result is too large")
    return result


def test_simple_interest():
    assert simple_interest(1000, 5, 2) == 100
    assert simple_interest(5000, 10, 1) == 500
    assert simple_interest(2000, 0, 3) == 0
    for bad in ((-1000, 5, 2), (1000, float("nan"), 2), (1000, 5, True), (1e308, 1e308, 1)):
        try:
            simple_interest(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_simple_interest()
    amount = float(input("Principal amount: "))
    percent = float(input("Interest rate (%): "))
    time = float(input("Time in years: "))
    print("Simple interest:", simple_interest(amount, percent, time))
