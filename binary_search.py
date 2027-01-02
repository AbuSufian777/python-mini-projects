def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def main():
    numbers = [2, 5, 8, 12, 16, 23, 38, 56]
    target = int(input("Enter number to search: "))
    index = binary_search(numbers, target)
    if index == -1:
        print("Number not found")
    else:
        print("Found at index", index)


if __name__ == "__main__":
    main()
