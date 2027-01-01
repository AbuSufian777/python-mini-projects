def multiplication_table(number, limit=10):
    return [f'{number} x {i} = {number * i}' for i in range(1, limit + 1)]


def main():
    number = int(input('Enter a number: '))
    for line in multiplication_table(number):
        print(line)


if __name__ == '__main__':
    main()
