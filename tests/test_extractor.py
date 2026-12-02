"""Tests for pdftoolkit.extractor."""

import pytest

from pdftoolkit.extractor import PDFTextExtractor


@pytest.fixture
def sample_pdf(tmp_path):
    """Create a small valid PDF for testing (requires reportlab)."""
    reportlab = pytest.importorskip("reportlab")
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    pdf_path = tmp_path / "sample.pdf"
    c = canvas.Canvas(str(pdf_path), pagesize=A4)
    c.drawString(50, 750, "This is a sample document for testing.")
    c.drawString(50, 730, "The quick brown fox jumps over the lazy dog.")
    c.save()
    return str(pdf_path)


class TestDependencies:
    def test_check_dependencies_returns_dict(self):
        deps = PDFTextExtractor().check_dependencies()
        assert isinstance(deps, dict)
        assert "pdftotext" in deps
        assert "tesseract" in deps
        assert "pdfimages" in deps

    def test_python_always_available(self):
        assert PDFTextExtractor().check_dependencies()["python"] is True


class TestProcessPdf:
    def test_missing_file_raises(self, tmp_path):
        extractor = PDFTextExtractor(str(tmp_path / "out"))
        with pytest.raises(FileNotFoundError):
            extractor.process_pdf(str(tmp_path / "does_not_exist.pdf"))

    def test_end_to_end_extraction(self, sample_pdf, tmp_path):
        extractor = PDFTextExtractor(str(tmp_path / "out"))
        result = extractor.process_pdf(sample_pdf, include_ocr=False)
        assert result["pdf_name"] == "sample.pdf"
        assert "sample document" in result["direct_text"]
        assert "quick brown fox" in result["pypdf2_text"]

    def test_save_results_txt(self, sample_pdf, tmp_path):
        out_dir = tmp_path / "out"
        extractor = PDFTextExtractor(str(out_dir))
        result = extractor.process_pdf(sample_pdf, include_ocr=False)
        extractor.save_results(result, "txt")
        txt_file = out_dir / "sample_extracted.txt"
        assert txt_file.exists()
        assert "sample document" in txt_file.read_text(encoding="utf-8")

    def test_save_results_json(self, sample_pdf, tmp_path):
        import json

        out_dir = tmp_path / "out"
        extractor = PDFTextExtractor(str(out_dir))
        result = extractor.process_pdf(sample_pdf, include_ocr=False)
        extractor.save_results(result, "json")
        json_file = out_dir / "sample_extracted.json"
        data = json.loads(json_file.read_text(encoding="utf-8"))
        assert data["pdf_name"] == "sample.pdf"

    def test_summary_contains_counts(self, sample_pdf, tmp_path):
        extractor = PDFTextExtractor(str(tmp_path / "out"))
        result = extractor.process_pdf(sample_pdf, include_ocr=False)
        summary = extractor.extract_summary(result)
        assert "sample.pdf" in summary
        assert "Direct text" in summary
