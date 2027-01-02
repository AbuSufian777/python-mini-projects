def merge_sorted_lists(first, second):
    merged = []
    i = 0
    j = 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1
    merged.extend(first[i:])
    merged.extend(second[j:])
    return merged


def main():
    first = [1, 3, 5, 7]
    second = [2, 4, 6, 8, 10]
    print("Merged list:", merge_sorted_lists(first, second))


if __name__ == "__main__":
    main()
