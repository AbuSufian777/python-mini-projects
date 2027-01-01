def days_in_month(month, year):
    if month in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if month in (4, 6, 9, 11):
        return 30
    if month == 2:
        leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        return 29 if leap else 28
    return None


def main():
    month = int(input('Enter month (1-12): '))
    year = int(input('Enter year: '))
    days = days_in_month(month, year)
    if days is None:
        print('Invalid month.')
    else:
        print(f'Days: {days}')


if __name__ == '__main__':
    main()
