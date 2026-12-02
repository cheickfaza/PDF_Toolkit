"""
PDF Toolkit unified command-line interface.

Usage:
    pdftoolkit extract <pdf_file> [options]
    pdftoolkit clean <text_file> [options]
    pdftoolkit info
    pdftoolkit --version
"""

import argparse
import sys

from . import __version__
from .cleaner import TextCleanerExporter
from .extractor import PDFTextExtractor


def _print_missing_deps(deps):
    missing = [k for k, v in deps.items() if not v]
    if missing:
        print(f"Missing dependencies: {', '.join(missing)}")
        print(
            "Install them with:\n"
            "  sudo apt-get install -y poppler-utils tesseract-ocr "
            "tesseract-ocr-fra\n"
            "  pip install PyPDF2 Pillow"
        )
        return missing
    return []


def cmd_extract(args):
    extractor = PDFTextExtractor(args.output)

    if args.install_deps:
        extractor.install_dependencies()
        return 0

    deps = extractor.check_dependencies()
    if _print_missing_deps(deps):
        return 1

    result = extractor.process_pdf(
        args.pdf_file,
        languages=args.languages,
        include_ocr=not args.no_ocr,
        save_images=args.save_images,
    )
    extractor.save_results(result, args.format)
    print(extractor.extract_summary(result))
    return 0


def cmd_clean(args):
    cleaner = TextCleanerExporter()
    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    cleaner.process(args.input, args.output_dir, formats)
    return 0


def cmd_info(_args):
    deps = PDFTextExtractor().check_dependencies()
    print("PDF Toolkit dependency check:\n")
    descriptions = {
        "pdfimages": "pdfimages (poppler-utils) - image extraction",
        "tesseract": "tesseract - OCR engine",
        "pdftotext": "pdftotext (poppler-utils) - direct text extraction",
        "python": "Python runtime",
        "pillow": "Pillow - image handling",
        "pypdf2": "PyPDF2 - PDF reading",
    }
    for key, value in deps.items():
        status = "OK" if value else "MISSING"
        print(f"  [{status:>7}] {key}: {descriptions.get(key, key)}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="pdftoolkit",
        description=(
            "PDF Toolkit - free and open-source PDF toolbox: extract, "
            "clean and convert PDFs (with OCR), 100%% offline."
        ),
    )
    parser.add_argument(
        "--version", action="version", version=f"pdftoolkit {__version__}"
    )

    sub = parser.add_subparsers(dest="command")

    # extract
    p_extract = sub.add_parser(
        "extract", help="Extract text and images from a PDF (with OCR)"
    )
    p_extract.add_argument("pdf_file", help="Path to the PDF file")
    p_extract.add_argument(
        "-o", "--output", default="extracted_content", help="Output directory"
    )
    p_extract.add_argument(
        "-l", "--languages", default="fra+eng", help="OCR languages (e.g. fra+eng)"
    )
    p_extract.add_argument("--no-ocr", action="store_true", help="Disable OCR")
    p_extract.add_argument(
        "--save-images", action="store_true", help="Save extracted images"
    )
    p_extract.add_argument(
        "--format", choices=["txt", "json", "both"], default="both",
        help="Output format",
    )
    p_extract.add_argument(
        "--install-deps", action="store_true", help="Try to install dependencies"
    )
    p_extract.set_defaults(func=cmd_extract)

    # clean
    p_clean = sub.add_parser(
        "clean", help="Clean extracted text and export to TXT/PDF/Word"
    )
    p_clean.add_argument("input", help="Extracted text file to clean")
    p_clean.add_argument(
        "-o", "--output-dir", default="cleaned_output", help="Output directory"
    )
    p_clean.add_argument(
        "--formats", default="txt,pdf,docx",
        help="Comma-separated export formats: txt,pdf,docx",
    )
    p_clean.set_defaults(func=cmd_clean)

    # info
    p_info = sub.add_parser("info", help="Show dependency status")
    p_info.set_defaults(func=cmd_info)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if not getattr(args, "func", None):
        parser.print_help()
        return 1

    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
