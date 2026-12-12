
import re
from zxcvbn import zxcvbn


# ==========================================
# COMMON PASSWORD DATABASE
# ==========================================

COMMON_PASSWORDS = {
    "password",
    "password123",
    "password@123",
    "admin",
    "admin123",
    "qwerty",
    "qwerty123",
    "123456",
    "12345678",
    "123456789",
    "iloveyou",
    "welcome",
    "welcome123",
    "abc123",
    "letmein",
    "monkey",
    "dragon",
    "sunshine",
    "football",
    "princess"
}


# ==========================================
# PASSWORD ANALYSIS FUNCTION
# ==========================================

def analyze_password(password):

    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if password == "":
        return {
            "score": 0,
            "strength": "Empty",
            "common_password_detected": False,
            "checks": {
                "minimum_length": False,
                "uppercase": False,
                "lowercase": False,
                "number": False,
                "special_character": False
            },
            "suggestions": [
                "Please enter a password."
            ]
        }

    if len(password) > 72:
        return {
            "score": 0,
            "strength": "Too Long",
            "common_password_detected": False,
            "checks": {
                "maximum_length": False
            },
            "suggestions": [
                "Password exceeds the supported analysis limit of 72 characters.",
                "Use a password within the supported analysis limit."
            ]
        }

    checks = {
        "minimum_length": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"[0-9]", password)),
        "special_character": bool(
            re.search(r"[^A-Za-z0-9]", password)
        )
    }

    common_password_detected = (
        password.lower() in COMMON_PASSWORDS
    )

    result = zxcvbn(password)
    score = result["score"]

    if common_password_detected:
        strength = "Very Weak"
    elif score == 0:
        strength = "Very Weak"
    elif score == 1:
        strength = "Weak"
    elif score == 2:
        strength = "Fair"
    elif score == 3:
        strength = "Strong"
    else:
        strength = "Very Strong"

    suggestions = []

    if not checks["minimum_length"]:
        suggestions.append("Use at least 12 characters.")

    if not checks["uppercase"]:
        suggestions.append("Include uppercase letters.")

    if not checks["lowercase"]:
        suggestions.append("Include lowercase letters.")

    if not checks["number"]:
        suggestions.append("Include numbers.")

    if not checks["special_character"]:
        suggestions.append("Include special characters.")

    if common_password_detected:
        suggestions.append("Avoid commonly used passwords.")

    if result.get("feedback", {}).get("warning"):
        suggestions.append(
            result["feedback"]["warning"]
        )

    for suggestion in result.get(
        "feedback", {}
    ).get("suggestions", []):

        if suggestion not in suggestions:
            suggestions.append(suggestion)

    return {
        "score": score,
        "strength": strength,
        "common_password_detected": common_password_detected,
        "checks": checks,
        "suggestions": suggestions
    }
