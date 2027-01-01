def second_largest(numbers):
    unique = sorted(set(numbers))
    if len(unique) < 2:
        return None
    return unique[-2]


def main():
    values = input('Enter numbers separated by spaces: ').split()
    numbers = [float(value) for value in values]
    result = second_largest(numbers)
    if result is None:
        print('Enter at least two different numbers.')
    else:
        print(f'Second largest: {result:g}')


if __name__ == '__main__':
    main()
