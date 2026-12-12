
from password_checker import analyze_password
from password_entropy import calculate_entropy
from password_report import generate_security_report


def test_security_report_generation():
    password = "V9#mQ2!xLp7@zR5"

    result = analyze_password(password)
    entropy_result = calculate_entropy(password)

    pdf = generate_security_report(
        result,
        entropy_result
    )

    assert isinstance(pdf, bytes)
    assert pdf.startswith(b"%PDF-")
    assert len(pdf) > 1000
