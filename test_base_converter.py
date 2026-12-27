from base_converter import base_to_decimal, convert_number, decimal_to_base, is_valid


def test_decimal_to_base():
    assert decimal_to_base(10, 2) == "1010"
    assert decimal_to_base(10, 8) == "12"
    assert decimal_to_base(255, 16) == "FF"
    assert decimal_to_base(0, 2) == "0"
    assert decimal_to_base(-10, 2) == "-1010"


def test_base_to_decimal():
    assert base_to_decimal("1010", 2) == 10
    assert base_to_decimal("12", 8) == 10
    assert base_to_decimal("FF", 16) == 255
    assert base_to_decimal("ff", 16) == 255
    assert base_to_decimal("-1010", 2) == -10
    assert base_to_decimal("0xFF", 16) == 255


def test_convert_number():
    assert convert_number("1010", 2, 16) == "A"
    assert convert_number("FF", 16, 2) == "11111111"
    assert convert_number("17", 8, 10) == "15"
    assert convert_number("42", 10, 10) == "42"


def test_validation():
    assert is_valid("1010", 2) is True
    assert is_valid("102", 2) is False
    assert is_valid("89", 8) is False
    assert is_valid("G1", 16) is False
    assert is_valid("", 10) is False
    assert is_valid("-", 10) is False
    try:
        convert_number("102", 2, 10)
        assert False
    except ValueError:
        pass
    try:
        convert_number("10", 3, 10)
        assert False
    except ValueError:
        pass
    assert is_valid("0x10", 10) is False
    assert base_to_decimal("-0xFF", 16) == -255
    for bad_call in (
        lambda: convert_number("10", 2.0, 10),
        lambda: decimal_to_base(True, 2),
    ):
        try:
            bad_call()
            assert False
        except ValueError:
            pass


if __name__ == "__main__":
    test_decimal_to_base()
    test_base_to_decimal()
    test_convert_number()
    test_validation()
    print("All base converter tests passed.")
