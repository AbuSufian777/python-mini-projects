def fizzbuzz(limit):
    result = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            result.append('FizzBuzz')
        elif number % 3 == 0:
            result.append('Fizz')
        elif number % 5 == 0:
            result.append('Buzz')
        else:
            result.append(str(number))
    return result


def main():
    limit = int(input('Enter a limit: '))
    for value in fizzbuzz(limit):
        print(value)


if __name__ == '__main__':
    main()
