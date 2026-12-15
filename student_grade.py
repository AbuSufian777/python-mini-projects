# Student Grade Checker
# Reads marks (out of 100) and prints the letter grade.


def get_grade(marks):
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
    marks = float(input("Enter your marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks. Please enter a value between 0 and 100.")
        return

    grade = get_grade(marks)
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()
