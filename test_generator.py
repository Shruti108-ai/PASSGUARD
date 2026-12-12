
import pytest
import string
from password_generator import generate_password


def test_default_password_generation():
    password = generate_password(length=16)
    assert len(password) == 16
    assert any(c.isupper() for c in password)
    assert any(c.islower() for c in password)
    assert any(c.isdigit() for c in password)
    assert any(c in string.punctuation for c in password)


def test_custom_password_length():
    password = generate_password(length=24)
    assert len(password) == 24


def test_uppercase_only():
    password = generate_password(
        length=12,
        use_uppercase=True,
        use_lowercase=False,
        use_numbers=False,
        use_symbols=False
    )
    assert all(c in string.ascii_uppercase for c in password)


def test_numbers_only():
    password = generate_password(
        length=12,
        use_uppercase=False,
        use_lowercase=False,
        use_numbers=True,
        use_symbols=False
    )
    assert all(c in string.digits for c in password)


def test_invalid_options():
    with pytest.raises(ValueError):
        generate_password(
            length=12,
            use_uppercase=False,
            use_lowercase=False,
            use_numbers=False,
            use_symbols=False
        )


def test_zero_length():
    with pytest.raises(ValueError):
        generate_password(length=0)


def test_negative_length():
    with pytest.raises(ValueError):
        generate_password(length=-5)


def test_non_integer_length():
    with pytest.raises(ValueError):
        generate_password(length=16.5)
