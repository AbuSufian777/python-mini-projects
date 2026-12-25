import math


def calculate(num1, operator, num2):
    if not math.isfinite(num1) or not math.isfinite(num2):
        raise ValueError("Numbers must be finite.")
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            raise ValueError("Cannot divide by zero.")
        return num1 / num2
    raise ValueError("Invalid operator. Please use +, -, * or /.")


def main():
    print("=== Simple Calculator ===")
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        num2 = float(input("Enter second number: "))
        result = calculate(num1, operator, num2)
    except ValueError as error:
        print("Error:", error)
        return
    print(f"{num1} {operator} {num2} = {result}")


if __name__ == "__main__":
    main()
