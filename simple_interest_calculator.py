def simple_interest(principal, rate, years):
    return principal * rate * years / 100


def test_simple_interest():
    assert simple_interest(1000, 5, 2) == 100
    assert simple_interest(5000, 10, 1) == 500
    assert simple_interest(2000, 0, 3) == 0


if __name__ == "__main__":
    test_simple_interest()
    amount = float(input("Principal amount: "))
    percent = float(input("Interest rate (%): "))
    time = float(input("Time in years: "))
    print("Simple interest:", simple_interest(amount, percent, time))
