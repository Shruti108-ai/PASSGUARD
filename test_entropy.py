
import math
import pytest
from password_entropy import calculate_entropy
from zxcvbn import zxcvbn


def test_empty_password():
    result = calculate_entropy("")
    assert result["entropy"] == 0
    assert result["strength"] == "Not entered"
    assert result["guesses"] == 0


def test_weak_password():
    result = calculate_entropy("hello")
    assert result["entropy"] >= 0
    assert result["guesses"] >= 1


def test_strong_password():
    result = calculate_entropy("V9#mQ2!xLp7@zR5")
    assert result["entropy"] > 0
    assert result["strength"] in [
        "Very Weak", "Weak", "Medium", "Strong", "Very Strong"
    ]


def test_entropy_formula():
    password = "Example!Pass123"
    result = calculate_entropy(password)
    expected = round(math.log2(max(1, zxcvbn(password)["guesses"])), 2)

    assert result["entropy"] == expected


from decimal import Decimal

def test_guess_count():
    result = calculate_entropy("hello123")

    assert isinstance(result["guesses"], (int, Decimal))
    assert result["guesses"] >= 1


def test_result_structure():
    result = calculate_entropy("TestPassword123!")

    assert "entropy" in result
    assert "strength" in result
    assert "guesses" in result
