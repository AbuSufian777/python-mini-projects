def count_vowels(text):
    return sum(1 for char in text.lower() if char in 'aeiou')


def main():
    text = input('Enter text: ')
    print(f'Vowels: {count_vowels(text)}')


if __name__ == '__main__':
    main()





