import math


def calculate_bmi(weight, height):
    if isinstance(weight, bool) or isinstance(height, bool):
        raise ValueError("Weight and height must be numbers.")
    if not isinstance(weight, (int, float)) or not isinstance(height, (int, float)):
        raise ValueError("Weight and height must be numbers.")
    if not math.isfinite(weight) or not math.isfinite(height):
        raise ValueError("Weight and height must be numbers.")
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be greater than zero.")
    try:
        result = weight / (height * height)
    except ZeroDivisionError:
        raise ValueError("BMI is too large.")
    if not math.isfinite(result):
        raise ValueError("BMI is too large.")
    return result


def bmi_category(bmi):
    if isinstance(bmi, bool) or not isinstance(bmi, (int, float)) or not math.isfinite(bmi) or bmi <= 0:
        raise ValueError("BMI must be a positive number.")
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"


def main():
    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in metre: "))
        bmi = calculate_bmi(weight, height)
    except ValueError as error:
        print("Error:", error)
        return
    print("Your BMI is:", round(bmi, 2))
    category = bmi_category(bmi)
    if category == "normal":
        print("Your weight is normal")
    else:
        print("You are", category)


if __name__ == "__main__":
    main()
