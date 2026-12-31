import math


def calculate(num1, operator, num2):
    if isinstance(num1, bool) or isinstance(num2, bool):
        raise ValueError("Numbers must be finite.")
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise ValueError("Numbers must be finite.")
    if not math.isfinite(num1) or not math.isfinite(num2):
        raise ValueError("Numbers must be finite.")
    if isinstance(operator, str):
        operator = operator.strip()
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            raise ValueError("Cannot divide by zero.")
        result = num1 / num2
    else:
        raise ValueError("Invalid operator. Please use +, -, * or /.")
    if not math.isfinite(result):
        raise ValueError("Result is too large.")
    return result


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
