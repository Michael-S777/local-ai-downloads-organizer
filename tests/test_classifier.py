from pathlib import Path

from src.classifier import classify_file


def test_extension_rule_for_pdf(tmp_path: Path) -> None:
    test_file = tmp_path / "example.pdf"
    test_file.write_text("test", encoding="utf-8")
    decision = classify_file(test_file)
    assert decision.category == "Documents"


def test_keyword_rule_for_resume(tmp_path: Path) -> None:
    test_file = tmp_path / "my_resume_final"
    test_file.write_text("test", encoding="utf-8")
    decision = classify_file(test_file)
    assert decision.category == "Job_Applications"
