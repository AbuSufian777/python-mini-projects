def remove_duplicates(items):
    result = []
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def main():
    numbers = [1, 2, 2, 3, 4, 4, 4, 5, 1]
    print("Original list:", numbers)
    print("Without duplicates:", remove_duplicates(numbers))


if __name__ == "__main__":
    main()
