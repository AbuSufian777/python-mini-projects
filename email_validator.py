def is_valid_email(email):
    if not isinstance(email, str):
        return False
    email = email.strip()
    if len(email) > 254:
        return False
    if email.count("@") != 1 or " " in email:
        return False
    name, domain = email.split("@")
    if not name or len(name) > 64 or len(domain) > 253 or "." not in domain:
        return False
    if name.startswith(".") or name.endswith(".") or ".." in name:
        return False
    if not all(char.isalnum() or char in "._%+-" for char in name):
        return False
    parts = domain.split(".")
    for part in parts:
        if not part or part.startswith("-") or part.endswith("-"):
            return False
        if not all(char.isalnum() or char == "-" for char in part):
            return False
    return len(parts[-1]) >= 2 and parts[-1].isalpha()


def test_is_valid_email():
    assert is_valid_email("student@example.com")
    assert is_valid_email("first.last@university.edu.bd")
    assert not is_valid_email("studentexample.com")
    assert not is_valid_email("student@example")
    assert not is_valid_email("@example.com")
    assert not is_valid_email(".student@example.com")
    assert not is_valid_email("stu..dent@example.com")
    assert not is_valid_email("student@-example.com")
    assert not is_valid_email("student@example-.com")
    assert not is_valid_email("student@exa_mple.com")
    assert not is_valid_email("student@example.c0m")
    assert not is_valid_email(None)
    assert not is_valid_email("a" * 65 + "@example.com")


if __name__ == "__main__":
    test_is_valid_email()
    value = input("Enter an email address: ")
    if is_valid_email(value):
        print("Valid email")
    else:
        print("Invalid email")
