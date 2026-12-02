"""Tests for pdftoolkit.cleaner."""

import os

import pytest

from pdftoolkit.cleaner import TextCleanerExporter


@pytest.fixture
def cleaner():
    return TextCleanerExporter()


class TestCleanText:
    def test_removes_stamps(self, cleaner):
        text = "CONFIDENTIEL\nThis is a real sentence.\nURGENT"
        cleaned = cleaner.clean_text(text)
        assert "CONFIDENTIEL" not in cleaned
        assert "URGENT" not in cleaned
        assert "This is a real sentence." in cleaned

    def test_removes_table_noise(self, cleaner):
        text = "------------------------\nReal content line\n======================"
        cleaned = cleaner.clean_text(text)
        assert "------------------------" not in cleaned
        assert "======================" not in cleaned
        assert "Real content line" in cleaned

    def test_removes_dates_and_times(self, cleaner):
        text = "Date: 12/05/2024 and 14:30\nKeep this line"
        cleaned = cleaner.clean_text(text)
        assert "12/05/2024" not in cleaned
        assert "14:30" not in cleaned
        assert "Keep this line" in cleaned

    def test_ocr_corrections(self, cleaner):
        cleaned = cleaner.clean_line("pour In nouveau projet de Ia ville")
        assert "pour un nouveau projet" in cleaned
        assert "de la ville" in cleaned

    def test_empty_text(self, cleaner):
        assert cleaner.clean_text("") == ""

    def test_collapses_spaces(self, cleaner):
        assert cleaner.clean_line("hello    world") == "hello world"


class TestFileOperations:
    def test_create_clean_text_file(self, cleaner, tmp_path):
        src = tmp_path / "extracted.txt"
        src.write_text(
            "=== OCR TEXT ===\nCONFIDENTIEL\nA sentence to keep.\n",
            encoding="utf-8",
        )
        out = tmp_path / "cleaned.txt"
        result = cleaner.create_clean_text_file(str(src), str(out))
        content = out.read_text(encoding="utf-8")
        assert "CONFIDENTIEL" not in content
        assert "A sentence to keep." in content
        assert result == content

    def test_pdf_export(self, cleaner, tmp_path):
        out = tmp_path / "output.pdf"
        cleaner.create_pdf_from_text("Line one.\nLine two.", str(out))
        assert out.exists()
        assert out.stat().st_size > 0

    def test_docx_export(self, cleaner, tmp_path):
        out = tmp_path / "output.docx"
        cleaner.create_word_from_text("Paragraph one.\n\nParagraph two.", str(out))
        assert out.exists()
        assert out.stat().st_size > 0

    def test_process_full_pipeline(self, cleaner, tmp_path):
        src = tmp_path / "extracted.txt"
        src.write_text(
            "=== OCR TEXT ===\nURGENT\nReal content here.\n",
            encoding="utf-8",
        )
        out_dir = tmp_path / "out"
        txt_path = cleaner.process(str(src), str(out_dir))
        assert os.path.exists(txt_path)
        assert (out_dir / "extracted_cleaned.pdf").exists()
        assert (out_dir / "extracted_cleaned.docx").exists()
