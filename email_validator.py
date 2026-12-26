def is_valid_email(email):
    email = email.strip()
    if email.count("@") != 1 or " " in email:
        return False
    name, domain = email.split("@")
    if not name or "." not in domain:
        return False
    parts = domain.split(".")
    return all(parts) and len(parts[-1]) >= 2


def test_is_valid_email():
    assert is_valid_email("student@example.com")
    assert is_valid_email("first.last@university.edu.bd")
    assert not is_valid_email("studentexample.com")
    assert not is_valid_email("student@example")
    assert not is_valid_email("@example.com")


if __name__ == "__main__":
    test_is_valid_email()
    value = input("Enter an email address: ")
    if is_valid_email(value):
        print("Valid email")
    else:
        print("Invalid email")
