digits = "0123456789ABCDEF"
supported_bases = [2, 8, 10, 16]


def check_base(base):
    if isinstance(base, bool) or not isinstance(base, int) or base not in supported_bases:
        raise ValueError("Base must be 2, 8, 10 or 16")


def clean_value(value, base):
    text = str(value).strip().upper()
    sign = ""
    if text.startswith("-") or text.startswith("+"):
        sign = "-" if text[0] == "-" else ""
        text = text[1:]
    prefixes = {2: "0B", 8: "0O", 16: "0X"}
    if base in prefixes and text.startswith(prefixes[base]):
        text = text[2:]
    return sign + text


def is_valid(value, base):
    check_base(base)
    text = clean_value(value, base)
    if text == "":
        return False
    start = 0
    if text[0] == "-":
        if len(text) == 1:
            return False
        start = 1
    allowed = digits[:base]
    for i in range(start, len(text)):
        if text[i] not in allowed:
            return False
    return True


def base_to_decimal(value, base):
    check_base(base)
    text = clean_value(value, base)
    if not is_valid(text, base):
        raise ValueError("Invalid number for base " + str(base))
    negative = False
    if text[0] == "-":
        negative = True
        text = text[1:]
    result = 0
    power = 0
    for i in range(len(text) - 1, -1, -1):
        digit_value = digits.index(text[i])
        result += digit_value * (base ** power)
        power += 1
    if negative:
        result = -result
    return result


def decimal_to_base(number, base):
    check_base(base)
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("Number must be an integer")
    if number == 0:
        return "0"
    negative = number < 0
    value = abs(number)
    result = ""
    while value > 0:
        remainder = value % base
        result = digits[remainder] + result
        value = value // base
    if negative:
        result = "-" + result
    return result


def convert_number(value, from_base, to_base):
    check_base(from_base)
    check_base(to_base)
    decimal_value = base_to_decimal(value, from_base)
    return decimal_to_base(decimal_value, to_base)


def main():
    print("Number Base Converter")
    print("Bases: 2 = Binary, 8 = Octal, 10 = Decimal, 16 = Hexadecimal")
    value = input("Enter number: ").strip()
    from_text = input("From base (2/8/10/16): ").strip()
    to_text = input("To base (2/8/10/16): ").strip()
    if not from_text.isdigit() or not to_text.isdigit():
        print("Base must be a number.")
        return
    try:
        result = convert_number(value, int(from_text), int(to_text))
        print("Result: " + result)
    except ValueError as error:
        print("Error: " + str(error))


if __name__ == "__main__":
    main()
