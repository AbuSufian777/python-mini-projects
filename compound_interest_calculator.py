def compound_interest(principal, rate, years):
    if principal < 0 or rate < 0 or years < 0:
        raise ValueError("Values cannot be negative")
    amount = principal * (1 + rate / 100) ** years
    return amount - principal


def main():
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter yearly interest rate (%): "))
    years = float(input("Enter time in years: "))
    interest = compound_interest(principal, rate, years)
    print("Compound interest is", round(interest, 2))
    print("Total amount is", round(principal + interest, 2))


if __name__ == "__main__":
    main()
