
from pathlib import Path
from pdf_report import generate_pdf_report


def test_pdf_report_generation(tmp_path):
    test_result = {
        "strength": "Strong",
        "score": 4,
        "entropy": 75.5
    }

    filename = tmp_path / "test_security_report.pdf"

    result = generate_pdf_report(
        password="ExampleStrongPassword@123",
        result=test_result,
        filename=str(filename)
    )

    pdf_file = Path(result)

    assert pdf_file.exists()
    assert pdf_file.stat().st_size > 0

    with open(pdf_file, "rb") as file:
        assert file.read(5) == b"%PDF-"
