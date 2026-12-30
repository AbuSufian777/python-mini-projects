import math


def get_grade(marks):
    if isinstance(marks, bool) or not isinstance(marks, (int, float)):
        raise ValueError("Marks must be between 0 and 100.")
    if not math.isfinite(marks) or marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "A-"
    elif marks >= 50:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"


def main():
    print("=== Student Grade Checker ===")
    try:
        marks = float(input("Enter your marks (0-100): "))
        grade = get_grade(marks)
    except ValueError:
        print("Invalid marks. Please enter a value between 0 and 100.")
        return
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()
