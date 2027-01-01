def sum_of_digits(number):
    return sum(int(digit) for digit in str(abs(number)))


def main():
    number = int(input('Enter an integer: '))
    print(f'Sum of digits: {sum_of_digits(number)}')


if __name__ == '__main__':
    main()





