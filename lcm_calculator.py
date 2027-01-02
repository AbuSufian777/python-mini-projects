import math


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)


def main():
    first = int(input("Enter first number: "))
    second = int(input("Enter second number: "))
    print("LCM is", lcm(first, second))


if __name__ == "__main__":
    main()
