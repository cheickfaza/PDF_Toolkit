"""
Batch processing example: extract and clean every PDF in a directory.

Run:
    python examples/batch_processing.py path/to/pdf_folder
"""

import sys
from pathlib import Path

from pdftoolkit import PDFTextExtractor, TextCleanerExporter


def main(input_dir: str):
    pdfs = sorted(Path(input_dir).glob("*.pdf"))
    if not pdfs:
        print(f"No PDF found in {input_dir}")
        return

    output_dir = Path("batch_output")
    output_dir.mkdir(exist_ok=True)

    for pdf in pdfs:
        print(f"\n=== {pdf.name} ===")

        # Extract
        extractor = PDFTextExtractor(output_dir=str(output_dir))
        result = extractor.process_pdf(str(pdf), languages="fra+eng")

        # Clean and export
        cleaner = TextCleanerExporter()
        cleaned = cleaner.clean_text(result["direct_text"])
        base = output_dir / pdf.stem
        cleaner.create_pdf_from_text(cleaned, f"{base}_cleaned.pdf")
        cleaner.create_word_from_text(cleaned, f"{base}_cleaned.docx")

    print(f"\nAll done! Results in {output_dir}/")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python examples/batch_processing.py <folder_with_pdfs>")
        sys.exit(1)
    main(sys.argv[1])
