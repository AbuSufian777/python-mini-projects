def prime_factors(number):
    factors = []
    divisor = 2
    remaining = abs(number)
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors.append(remaining)
    return factors


def main():
    number = int(input("Enter a number: "))
    if number < 2:
        print("Please enter a number greater than 1")
    else:
        print("Prime factors:", prime_factors(number))


if __name__ == "__main__":
    main()
