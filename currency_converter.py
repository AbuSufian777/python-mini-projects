# simple currency converter
# rates are approximate, just for practice

rates = {
    "USD": 122.0,   # 1 USD = 122 BDT approx
    "EUR": 132.0,
    "GBP": 155.0,
    "INR": 1.45,
}

amount = float(input("Enter amount in BDT: "))
currency = input("Convert to (USD/EUR/GBP/INR): ").upper()

if currency in rates:
    result = amount / rates[currency]
    print(amount, "BDT =", round(result, 2), currency)
else:
    print("Sorry, that currency is not in my list")
