
from password_checker import analyze_password


def test_empty_password():
    result = analyze_password("")
    assert result is not None


def test_weak_password():
    result = analyze_password("123456")
    assert result["score"] <= 1


def test_strong_password():
    result = analyze_password("Tr0ub4dor&3#Safe")
    assert result["score"] >= 2


def test_common_password():
    result = analyze_password("password123")
    assert result["common_password_detected"] is True


def test_long_password():
    result = analyze_password("A" * 100)
    assert result is not None


def test_special_characters():
    result = analyze_password("@#$%^&*!")
    assert result is not None


# Test 7: Unicode password
def test_unicode_password():
    result = analyze_password("Pässwörd🔐123!")
    assert result is not None


# Test 8: Spaces in password
def test_password_with_spaces():
    result = analyze_password("My Secure Password 123!")
    assert result is not None


# Test 9: Repeated characters
def test_repeated_characters():
    result = analyze_password("aaaaaaaaaaaaaaaa")
    assert result is not None

