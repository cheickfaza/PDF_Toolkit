"""
Text Cleaner and Exporter.

Cleans text extracted from PDFs (removes stamps, table noise and common
OCR mistakes) and exports the result to TXT, PDF or Word.

All processing happens locally: nothing is uploaded anywhere.
"""

import os
import re
import sys
from pathlib import Path
from typing import Optional


class TextCleanerExporter:
    """Clean extracted text and export it to TXT, PDF or Word."""

    def __init__(self):
        self.stamp_patterns = [
            # Common stamp patterns
            r"CONFIDENTIEL",
            r"URGENT",
            r"IMPORTANT",
            r"APPROUVÉ",
            r"REJETÉ",
            r"EN ATTENTE",
            r"VALIDÉ",
            r"SIGNÉ",
            r"[^a-zA-Z0-9\s]{3,}",  # Repeated non-alphanumeric symbols
            r"^[|\/\\\-_]{3,}$",  # Lines made of symbols only
            r"^\s*[|\/\\\-_]{1,}\s*$",  # Lines with just a few symbols
            r"^[A-Z]{2,}\s*$",  # All-caps lines (stamps)
            r"\b\d{2}\/\d{2}\/\d{4}\b",  # Dates (potential stamps)
            r"\b\d{2}:\d{2}\b",  # Times
            r"^[A-Z]+\s*\d{4}$",  # Year after capitals
        ]

        self.table_noise = [
            r"^\s*[|+\-]{5,}\s*$",  # Table lines
            r"^\s*={5,}\s*$",  # Separators
            r"^\s*-{5,}\s*$",  # Separators
            r"^\s*_+\s*$",  # Underlines
        ]

    def clean_text(self, text: str) -> str:
        """Clean text by removing stamps and table noise."""
        lines = text.split("\n")
        cleaned_lines = []

        for line in lines:
            line = line.strip()

            # Skip empty lines
            if not line:
                continue

            # Check whether the line looks like a stamp
            is_stamp = False
            for pattern in self.stamp_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    is_stamp = True
                    break

            # Check whether the line is table noise
            is_table_noise = False
            for pattern in self.table_noise:
                if re.search(pattern, line):
                    is_table_noise = True
                    break

            # Skip very short lines made of symbols
            if len(line) < 3 and re.search(r"[^a-zA-Z0-9\s]", line):
                is_stamp = True

            if not is_stamp and not is_table_noise:
                line = self.clean_line(line)
                if line:  # Only keep non-empty lines after cleaning
                    cleaned_lines.append(line)

        return "\n".join(cleaned_lines)

    def clean_line(self, line: str) -> str:
        """Clean a single line: characters, spaces and OCR mistakes."""
        # Replace problematic characters
        line = re.sub(
            r"[^\w\sàâäéèêëïîôöùûüÿçÀÂÄÉÈÊËÏÎÔÖÙÛÜŸÇ\.,;:!?\'\"\-\(\)]",
            " ",
            line,
        )

        # Collapse multiple spaces
        line = re.sub(r"\s+", " ", line)

        # Fix common OCR mistakes
        corrections = {
            "deI": "de",
            "Ia": "la",
            "pour In": "pour un",
            "de In": "de un",
            "et In": "et un",
            "a In": "a un",
        }

        for wrong, correct in corrections.items():
            line = line.replace(wrong, correct)

        return line.strip()

    def extract_from_file(self, file_path: str) -> str:
        """Read a text file and clean it (OCR section first if present)."""
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Prefer the OCR section when available
        ocr_start = content.find("=== TEXTE OCR ===")
        if ocr_start == -1:
            ocr_start = content.find("=== OCR TEXT ===")
        if ocr_start != -1:
            ocr_text = content[ocr_start:]
        else:
            ocr_text = content

        return self.clean_text(ocr_text)

    def create_clean_text_file(self, input_path: str, output_path: str) -> str:
        """Create a cleaned text file from an extracted text file."""
        cleaned_text = self.extract_from_file(input_path)

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned_text)

        print(f"Cleaned text saved: {output_path}")
        return cleaned_text

    def create_pdf_from_text(self, text: str, output_path: str):
        """Create a PDF file from cleaned text."""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            from reportlab.pdfgen import canvas
        except ImportError:
            print("reportlab is required to export to PDF:")
            print(f"  {sys.executable} -m pip install reportlab")
            return

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)

        # Register a font that supports French accents
        font_name = "Helvetica"
        for candidate in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
            if os.path.exists(candidate):
                try:
                    pdfmetrics.registerFont(TTFont("DejaVu", candidate))
                    font_name = "DejaVu"
                except Exception:
                    pass
                break

        c = canvas.Canvas(str(output_path), pagesize=A4)
        width, height = A4

        margin = 50
        font_size = 11
        line_height = 14

        c.setFont(font_name, font_size)
        y_position = height - margin

        for line in text.split("\n"):
            if y_position < margin:
                c.showPage()
                y_position = height - margin
                c.setFont(font_name, font_size)

            # Wrap long lines
            if len(line) > 80:
                words = line.split(" ")
                current_line = ""

                for word in words:
                    test_line = (
                        current_line + " " + word if current_line else word
                    )
                    if len(test_line) < 80:
                        current_line = test_line
                    else:
                        if current_line:
                            c.drawString(margin, y_position, current_line)
                            y_position -= line_height
                        current_line = word

                if current_line:
                    c.drawString(margin, y_position, current_line)
                    y_position -= line_height
            else:
                c.drawString(margin, y_position, line)
                y_position -= line_height

        c.save()
        print(f"PDF created: {output_path}")

    def create_word_from_text(self, text: str, output_path: str):
        """Create a Word document from cleaned text."""
        try:
            from docx import Document
            from docx.shared import Pt
        except ImportError:
            print("python-docx is required to export to Word:")
            print(f"  {sys.executable} -m pip install python-docx")
            return

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)

        doc = Document()

        # Configure the default style
        style = doc.styles["Normal"]
        style.font.name = "Times New Roman"
        style.font.size = Pt(11)

        for para_text in text.split("\n\n"):
            if para_text.strip():
                doc.add_paragraph(para_text.strip())

        doc.save(output_path)
        print(f"Word document created: {output_path}")

    def process(
        self,
        input_path: str,
        output_dir: str,
        formats: Optional[list] = None,
    ) -> str:
        """Full pipeline: read extracted text, clean it and export.

        Returns the path of the cleaned TXT file.
        """
        formats = formats or ["txt", "pdf", "docx"]
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)

        base = Path(input_path).stem
        txt_path = out / f"{base}_cleaned.txt"
        cleaned_text = self.create_clean_text_file(input_path, str(txt_path))

        if "pdf" in formats:
            self.create_pdf_from_text(cleaned_text, str(out / f"{base}_cleaned.pdf"))
        if "docx" in formats:
            self.create_word_from_text(cleaned_text, str(out / f"{base}_cleaned.docx"))

        return str(txt_path)


def main():
    """Standalone CLI entry point for the cleaner module."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Clean extracted PDF text and export to TXT/PDF/Word"
    )
    parser.add_argument("input", help="Extracted text file to clean")
    parser.add_argument(
        "-o", "--output-dir", default="cleaned_output", help="Output directory"
    )
    parser.add_argument(
        "--formats",
        default="txt,pdf,docx",
        help="Comma-separated export formats: txt,pdf,docx",
    )

    args = parser.parse_args()

    cleaner = TextCleanerExporter()
    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    cleaner.process(args.input, args.output_dir, formats)


if __name__ == "__main__":
    main()
