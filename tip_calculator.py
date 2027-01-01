def calculate_tip(bill, percent, people=1):
    if people < 1:
        return None
    tip = bill * percent / 100
    total = bill + tip
    return tip, total, total / people


def main():
    bill = float(input('Enter bill amount: '))
    percent = float(input('Enter tip percent: '))
    people = int(input('Enter number of people: '))
    result = calculate_tip(bill, percent, people)
    if result is None:
        print('People must be at least 1.')
    else:
        tip, total, each = result
        print(f'Tip: {tip:.2f}')
        print(f'Total: {total:.2f}')
        print(f'Each person: {each:.2f}')


if __name__ == '__main__':
    main()
