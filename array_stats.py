import math


def check_numbers(numbers):
    if not isinstance(numbers, (list, tuple)) or len(numbers) == 0:
        raise ValueError("numbers must not be empty")
    clean = []
    for number in numbers:
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise ValueError("every value must be a number")
        if not math.isfinite(number):
            raise ValueError("every value must be finite")
        clean.append(float(number))
    return clean


def mean(numbers):
    values = check_numbers(numbers)
    return math.fsum(value / len(values) for value in values)


def median(numbers):
    values = check_numbers(numbers)
    values.sort()
    middle = len(values) // 2
    if len(values) % 2 == 1:
        return values[middle]
    return values[middle - 1] / 2 + values[middle] / 2


def mode(numbers):
    values = check_numbers(numbers)
    counts = {}
    for value in values:
        if value in counts:
            counts[value] = counts[value] + 1
        else:
            counts[value] = 1
    highest_count = max(counts.values())
    result = []
    for value, count in counts.items():
        if count == highest_count:
            result.append(value)
    result.sort()
    return result


def value_range(numbers):
    values = check_numbers(numbers)
    result = max(values) - min(values)
    if not math.isfinite(result):
        raise ValueError("range is too large")
    return result


def second_largest(numbers):
    values = check_numbers(numbers)
    unique_values = []
    for value in values:
        if value not in unique_values:
            unique_values.append(value)
    if len(unique_values) < 2:
        return None
    unique_values.sort()
    return unique_values[-2]


def array_summary(numbers):
    values = check_numbers(numbers)
    return {
        "count": len(values),
        "mean": round(mean(values), 2),
        "median": median(values),
        "mode": mode(values),
        "range": value_range(values),
        "largest": max(values),
        "smallest": min(values),
        "second_largest": second_largest(values),
    }


if __name__ == "__main__":
    sample = [10, 20, 20, 30, 40]
    print(array_summary(sample))
