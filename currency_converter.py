import math


RATES = {
    "USD": 122.0,
    "EUR": 132.0,
    "GBP": 155.0,
    "INR": 1.45,
}


def convert_from_bdt(amount, currency):
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a number.")
    if not math.isfinite(amount) or amount < 0:
        raise ValueError("Amount cannot be negative.")
    if not isinstance(currency, str):
        raise ValueError("Sorry, that currency is not in my list")
    code = currency.strip().upper()
    if code not in RATES:
        raise ValueError("Sorry, that currency is not in my list")
    return round(amount / RATES[code], 2)


def main():
    try:
        amount = float(input("Enter amount in BDT: "))
    except ValueError:
        print("Amount must be a number.")
        return
    currency = input("Convert to (USD/EUR/GBP/INR): ")
    try:
        result = convert_from_bdt(amount, currency)
    except ValueError as error:
        print(error)
        return
    print(amount, "BDT =", result, currency.strip().upper())


if __name__ == "__main__":
    main()
