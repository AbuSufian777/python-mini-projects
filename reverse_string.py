def reverse_string(text):
    reversed_text = ''
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text


def main():
    text = input('Enter text: ')
    print(f'Reversed: {reverse_string(text)}')


if __name__ == '__main__':
    main()
