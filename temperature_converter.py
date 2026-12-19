# Convert temperatures between Celsius, Fahrenheit and Kelvin

def convert(value, source, target):
    # First change everything into Celsius
    if source == "f":
        celsius = (value - 32) * 5 / 9
    elif source == "k":
        celsius = value - 273.15
    else:
        celsius = value

    # Then change Celsius into the target unit
    if target == "f":
        return celsius * 9 / 5 + 32
    if target == "k":
        return celsius + 273.15
    return celsius


def main():
    print("Units: c = Celsius, f = Fahrenheit, k = Kelvin")
    source = input("Convert from (c/f/k): ").strip().lower()
    target = input("Convert to (c/f/k): ").strip().lower()

    if source not in ("c", "f", "k") or target not in ("c", "f", "k"):
        print("Please use only c, f or k for the units.")
        return

    try:
        value = float(input("Enter the temperature: "))
    except ValueError:
        print("Temperature must be a number.")
        return

    # Nothing can be colder than absolute zero
    if source == "k" and value < 0:
        print("Kelvin temperature cannot be negative.")
        return

    result = convert(value, source, target)
    print(f"{value:g} {source.upper()} = {result:.2f} {target.upper()}")


if __name__ == "__main__":
    main()
