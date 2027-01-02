def median(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def main():
    text = input("Enter numbers separated by spaces: ")
    numbers = [float(value) for value in text.split()]
    if numbers:
        print("Median is", median(numbers))
    else:
        print("Please enter at least one number")


if __name__ == "__main__":
    main()
