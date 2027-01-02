def bubble_sort(numbers):
    result = numbers.copy()
    size = len(result)
    for i in range(size):
        swapped = False
        for j in range(size - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main():
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Original list:", numbers)
    print("Sorted list:", bubble_sort(numbers))


if __name__ == "__main__":
    main()
