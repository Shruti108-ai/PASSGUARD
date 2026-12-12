
import secrets
import string


def generate_password(
    length=16,
    use_uppercase=True,
    use_lowercase=True,
    use_numbers=True,
    use_symbols=True
):
    characters = ""

    required_characters = []

    if use_uppercase:
        characters += string.ascii_uppercase
        required_characters.append(secrets.choice(string.ascii_uppercase))

    if use_lowercase:
        characters += string.ascii_lowercase
        required_characters.append(secrets.choice(string.ascii_lowercase))

    if use_numbers:
        characters += string.digits
        required_characters.append(secrets.choice(string.digits))

    if use_symbols:
        symbols = "!@#$%^&*()-_=+"
        characters += symbols
        required_characters.append(secrets.choice(symbols))

    if not characters:
        raise ValueError("Select at least one character type.")

    if not isinstance(length, int) or isinstance(length, bool):
     raise ValueError("Password length must be an integer.")

    if length < 1:
        raise ValueError("Password length must be positive.")

    if length < len(required_characters):
        raise ValueError("Password length is too short for selected options.")

    remaining = [
        secrets.choice(characters)
        for _ in range(length - len(required_characters))
    ]

    password_characters = required_characters + remaining

    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)
