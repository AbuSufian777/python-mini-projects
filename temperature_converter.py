import math


def convert(value, source, target):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Temperature must be a finite number.")
    if not math.isfinite(value):
        raise ValueError("Temperature must be a finite number.")
    if isinstance(source, str):
        source = source.strip().lower()
    if isinstance(target, str):
        target = target.strip().lower()
    if source not in ("c", "f", "k") or target not in ("c", "f", "k"):
        raise ValueError("Please use only c, f or k for the units.")
    lowest = {"c": -273.15, "f": -459.67, "k": 0}
    if value < lowest[source]:
        raise ValueError("Temperature cannot be below absolute zero.")
    if source == "f":
        celsius = (value - 32) * 5 / 9
    elif source == "k":
        celsius = value - 273.15
    else:
        celsius = value

    # Then change Celsius into the target unit
    if target == "f":
        result = celsius * 9 / 5 + 32
    elif target == "k":
        result = celsius + 273.15
    else:
        result = celsius
    if not math.isfinite(result):
        raise ValueError("Temperature is too large.")
    return result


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

    if not math.isfinite(value):
        print("Temperature must be a finite number.")
        return
    lowest = {"c": -273.15, "f": -459.67, "k": 0}
    if value < lowest[source]:
        print("Temperature cannot be below absolute zero.")
        return

    result = convert(value, source, target)
    print(f"{value:g} {source.upper()} = {result:.2f} {target.upper()}")


if __name__ == "__main__":
    main()
