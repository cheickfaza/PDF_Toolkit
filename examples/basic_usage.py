"""
Basic usage example: extract text from a PDF, clean it and export.

Run:
    python examples/basic_usage.py path/to/document.pdf
"""

import sys

from pdftoolkit import PDFTextExtractor, TextCleanerExporter


def main(pdf_path: str):
    # --- 1. Extract text from the PDF (with OCR) -----------------------
    extractor = PDFTextExtractor(output_dir="output")
    result = extractor.process_pdf(pdf_path, languages="fra+eng")
    print(extractor.extract_summary(result))

    # --- 2. Clean the extracted text -----------------------------------
    cleaner = TextCleanerExporter()
    cleaned_text = cleaner.clean_text(result["direct_text"])

    # --- 3. Export to multiple formats ---------------------------------
    cleaner.create_pdf_from_text(cleaned_text, "output/clean_document.pdf")
    cleaner.create_word_from_text(cleaned_text, "output/clean_document.docx")

    print("Done! See the output/ directory.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python examples/basic_usage.py <pdf_file>")
        sys.exit(1)
    main(sys.argv[1])
