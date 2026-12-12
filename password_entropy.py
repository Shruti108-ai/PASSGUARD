
import math
from zxcvbn import zxcvbn


def calculate_entropy(password):

    if not password:
        return {
            "entropy": 0,
            "strength": "Not entered",
            "guesses": 0
        }

    result = zxcvbn(password)

    # Estimate guessing entropy using zxcvbn
    guesses = result["guesses"]

    entropy = math.log2(max(1, guesses))

    if entropy < 28:
        strength = "Very Weak"
    elif entropy < 36:
        strength = "Weak"
    elif entropy < 60:
        strength = "Medium"
    elif entropy < 80:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "entropy": round(entropy, 2),
        "strength": strength,
        "guesses": guesses
    }
