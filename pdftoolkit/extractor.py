"""
PDF Text Extractor.

Extracts text from complex PDFs (including scanned documents) using
three complementary methods: pdftotext (layout), PyPDF2 and OCR via
Tesseract. Can also extract embedded images for OCR processing.

All processing happens locally: nothing is uploaded anywhere.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional


class PDFTextExtractor:
    """Extract text and images from PDF files using multiple methods."""

    def __init__(self, output_dir: str = "extracted_content"):
        self.output_dir = Path(output_dir)

    def check_dependencies(self) -> Dict[str, bool]:
        """Check which required external dependencies are available."""
        deps = {
            "pdfimages": shutil.which("pdfimages") is not None,
            "tesseract": shutil.which("tesseract") is not None,
            "pdftotext": shutil.which("pdftotext") is not None,
            "python": True,
        }

        try:
            import PIL  # noqa: F401

            deps["pillow"] = True
        except ImportError:
            deps["pillow"] = False

        try:
            import PyPDF2  # noqa: F401

            deps["pypdf2"] = True
        except ImportError:
            deps["pypdf2"] = False

        return deps

    def install_dependencies(self):
        """Try to install missing system and Python dependencies."""
        print("Installing dependencies...")

        if sys.platform.startswith("linux"):
            subprocess.run(
                ["apt-get", "update"], check=False
            )
            subprocess.run(
                [
                    "apt-get", "install", "-y",
                    "poppler-utils", "tesseract-ocr", "tesseract-ocr-fra",
                ],
                check=False,
            )

        subprocess.run(
            [sys.executable, "-m", "pip", "install", "PyPDF2", "Pillow"],
            check=False,
        )

    def extract_text_direct(self, pdf_path: str) -> str:
        """Extract text directly with pdftotext (keeps layout)."""
        try:
            result = subprocess.run(
                ["pdftotext", "-layout", str(pdf_path), "-"],
                capture_output=True,
                text=True,
            )
            return result.stdout
        except Exception as e:
            print(f"Direct extraction error: {e}")
            return ""

    def extract_with_pypdf2(self, pdf_path: str) -> str:
        """Extract text with PyPDF2 (fallback method)."""
        try:
            import PyPDF2

            with open(pdf_path, "rb") as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for i, page in enumerate(reader.pages):
                    page_text = page.extract_text() or ""
                    text += f"\n--- Page {i + 1} ---\n{page_text}\n"
                return text
        except ImportError:
            print("PyPDF2 is not installed")
            return ""
        except Exception as e:
            print(f"PyPDF2 error: {e}")
            return ""

    def extract_images_from_pdf(self, pdf_path: str) -> List[str]:
        """Extract embedded images from the PDF with pdfimages."""
        temp_dir = tempfile.mkdtemp(prefix="pdftoolkit_")
        image_files: List[str] = []

        try:
            result = subprocess.run(
                ["pdfimages", "-all", str(pdf_path), f"{temp_dir}/image"],
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                for file in os.listdir(temp_dir):
                    if file.startswith("image-"):
                        image_files.append(os.path.join(temp_dir, file))

            return sorted(image_files)
        except Exception as e:
            print(f"Image extraction error: {e}")
            return []

    def ocr_image(self, image_path: str, languages: str = "fra+eng") -> str:
        """Run OCR on a single image with Tesseract."""
        try:
            with tempfile.TemporaryDirectory(prefix="pdftoolkit_ocr_") as tmp:
                base = os.path.join(tmp, "ocr")
                result = subprocess.run(
                    ["tesseract", str(image_path), base, "-l", languages],
                    capture_output=True,
                    text=True,
                )
                txt_path = base + ".txt"
                if result.returncode == 0 and os.path.exists(txt_path):
                    with open(txt_path, "r", encoding="utf-8") as f:
                        return f.read()
                return ""
        except Exception as e:
            print(f"OCR error on {image_path}: {e}")
            return ""

    def process_pdf(
        self,
        pdf_path: str,
        languages: str = "fra+eng",
        include_ocr: bool = True,
        save_images: bool = False,
    ) -> Dict:
        """Process a complete PDF and extract all its content."""
        pdf_path = Path(pdf_path)
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        self.output_dir.mkdir(exist_ok=True)
        print(f"Processing: {pdf_path.name}")

        result = {
            "pdf_name": pdf_path.name,
            "direct_text": "",
            "pypdf2_text": "",
            "ocr_text": "",
            "pages": [],
            "images": [],
            "errors": [],
        }

        # 1. Direct text extraction (pdftotext)
        print("Direct text extraction...")
        result["direct_text"] = self.extract_text_direct(str(pdf_path))

        # 2. Text extraction with PyPDF2
        print("Text extraction with PyPDF2...")
        result["pypdf2_text"] = self.extract_with_pypdf2(str(pdf_path))

        # 3. Image extraction and OCR
        image_files: List[str] = []
        if include_ocr:
            print("Extracting images...")
            image_files = self.extract_images_from_pdf(str(pdf_path))

            if save_images and image_files:
                images_dir = self.output_dir / "images"
                images_dir.mkdir(exist_ok=True)

            for i, image_file in enumerate(image_files):
                print(f"OCR image {i + 1}/{len(image_files)}...")

                # Save the image if requested
                if save_images:
                    dest_image = (
                        self.output_dir
                        / "images"
                        / f"image_{i + 1}{Path(image_file).suffix}"
                    )
                    shutil.copy2(image_file, dest_image)
                    result["images"].append(str(dest_image))

                # OCR
                ocr_text = self.ocr_image(image_file, languages)
                if ocr_text.strip():
                    result["pages"].append(
                        {
                            "page_number": i + 1,
                            "text": ocr_text,
                            "image_file": image_file,
                        }
                    )
                    result["ocr_text"] += f"\n--- Page {i + 1} ---\n{ocr_text}\n"

        # Clean up temporary image files
        if image_files:
            shutil.rmtree(os.path.dirname(image_files[0]), ignore_errors=True)

        return result

    def save_results(self, result: Dict, output_format: str = "both"):
        """Save extraction results as TXT and/or JSON."""
        base_name = Path(result["pdf_name"]).stem

        if output_format in ("txt", "both"):
            txt_file = self.output_dir / f"{base_name}_extracted.txt"
            with open(txt_file, "w", encoding="utf-8") as f:
                f.write(f"=== Text extraction of {result['pdf_name']} ===\n\n")

                if result["direct_text"].strip():
                    f.write("=== DIRECT TEXT ===\n")
                    f.write(result["direct_text"])
                    f.write("\n\n")

                if result["pypdf2_text"].strip():
                    f.write("=== PYPDF2 TEXT ===\n")
                    f.write(result["pypdf2_text"])
                    f.write("\n\n")

                if result["ocr_text"].strip():
                    f.write("=== OCR TEXT ===\n")
                    f.write(result["ocr_text"])
                    f.write("\n\n")

            print(f"Result saved: {txt_file}")

        if output_format in ("json", "both"):
            json_file = self.output_dir / f"{base_name}_extracted.json"
            with open(json_file, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            print(f"JSON result saved: {json_file}")

    def extract_summary(self, result: Dict) -> str:
        """Generate a short human-readable summary of the results."""
        return f"""
Extraction summary for {result['pdf_name']}:
- Direct text: {len(result['direct_text'])} characters
- PyPDF2 text: {len(result['pypdf2_text'])} characters
- OCR text: {len(result['ocr_text'])} characters
- Pages processed: {len(result['pages'])}
- Images extracted: {len(result['images'])}
"""


def main():
    """Standalone CLI entry point for the extractor module."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Extract text from complex PDFs with images and tables"
    )
    parser.add_argument("pdf_file", help="Path to the PDF file")
    parser.add_argument(
        "-o", "--output", default="extracted_content", help="Output directory"
    )
    parser.add_argument(
        "-l", "--languages", default="fra+eng", help="OCR languages (e.g. fra+eng)"
    )
    parser.add_argument("--no-ocr", action="store_true", help="Disable OCR")
    parser.add_argument(
        "--save-images", action="store_true", help="Save extracted images"
    )
    parser.add_argument(
        "--format",
        choices=["txt", "json", "both"],
        default="both",
        help="Output format",
    )
    parser.add_argument(
        "--install-deps", action="store_true", help="Install dependencies"
    )

    args = parser.parse_args()

    extractor = PDFTextExtractor(args.output)

    if args.install_deps:
        extractor.install_dependencies()
        return

    deps = extractor.check_dependencies()
    missing = [k for k, v in deps.items() if not v]

    if missing:
        print(f"Missing dependencies: {', '.join(missing)}")
        print("Use --install-deps to install them")
        return

    try:
        result = extractor.process_pdf(
            args.pdf_file,
            languages=args.languages,
            include_ocr=not args.no_ocr,
            save_images=args.save_images,
        )
        extractor.save_results(result, args.format)
        print(extractor.extract_summary(result))
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
