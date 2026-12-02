"""Pure-Python PDF operations used by the PDF Toolkit desktop app.

Everything here works fully offline. OCR requires the external Tesseract
and Poppler tools; when they are missing, text PDFs are still handled by
PyPDF2 alone.
"""

import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Tuple

from PyPDF2 import PdfReader, PdfWriter


def find_external_tools() -> Dict[str, bool]:
    """Detect optional external tools (OCR / high-fidelity extraction)."""
    return {
        "pdftotext": shutil.which("pdftotext") is not None,
        "pdfimages": shutil.which("pdfimages") is not None,
        "tesseract": shutil.which("tesseract") is not None,
    }


def count_pages(pdf_path: str) -> int:
    """Return the number of pages of a PDF."""
    reader = PdfReader(pdf_path)
    return len(reader.pages)


def extract_text_py(pdf_path: str) -> Tuple[str, int]:
    """Extract text with PyPDF2 (always available, bundled)."""
    reader = PdfReader(pdf_path)
    parts = []
    for i, page in enumerate(reader.pages, start=1):
        parts.append(f"--- Page {i} ---\n{page.extract_text() or ''}")
    return "\n\n".join(parts), len(reader.pages)


def extract_text_pdftotext(pdf_path: str) -> str:
    """Extract text with Poppler pdftotext (better layout), if available."""
    if shutil.which("pdftotext") is None:
        return ""
    try:
        result = subprocess.run(
            ["pdftotext", "-layout", str(pdf_path), "-"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        return result.stdout or ""
    except Exception:
        return ""


def extract_text_ocr(pdf_path: str, languages: str = "fra+eng") -> str:
    """OCR a scanned PDF through Tesseract, if available."""
    if not (shutil.which("tesseract") and shutil.which("pdfimages")):
        return ""
    from pdftoolkit.extractor import PDFTextExtractor

    extractor = PDFTextExtractor()
    image_files = extractor.extract_images_from_pdf(str(pdf_path))
    ocr_parts: List[str] = []
    try:
        for i, image_file in enumerate(image_files, start=1):
            ocr_text = extractor.ocr_image(image_file, languages)
            if ocr_text.strip():
                ocr_parts.append(f"--- OCR page {i} ---\n{ocr_text}")
    finally:
        if image_files:
            shutil.rmtree(
                str(Path(image_files[0]).parent), ignore_errors=True
            )
    return "\n\n".join(ocr_parts)


def extract_text(
    pdf_path: str,
    use_ocr: bool = False,
    languages: str = "fra+eng",
) -> Tuple[str, Dict]:
    """Extract the text of a PDF with the best available method.

    Returns (text, info) where info reports which methods were used.
    """
    pdf_path = str(pdf_path)
    tools = find_external_tools()

    direct_text = extract_text_pdftotext(pdf_path) if tools["pdftotext"] else ""
    py_text, page_count = extract_text_py(pdf_path)

    text = direct_text.strip() or py_text.strip()
    ocr_text = ""
    if use_ocr:
        ocr_text = extract_text_ocr(pdf_path, languages)
        if ocr_text.strip() and not text.strip():
            text = ocr_text

    info = {
        "pages": page_count,
        "chars": len(text),
        "used_pdftotext": bool(direct_text.strip()),
        "used_ocr": bool(ocr_text.strip()),
        "ocr_empty_result": use_ocr and not ocr_text.strip(),
    }
    return text, info


def parse_page_range(spec: str, total: int) -> List[int]:
    """Parse '1-3, 5' into a sorted list of 1-based page numbers."""
    pages = set()
    for chunk in str(spec).split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if "-" in chunk:
            start_s, end_s = chunk.split("-", 1)
            start, end = int(start_s), int(end_s)
            if start < 1 or end > total or start > end:
                raise ValueError(f"Range out of bounds: {chunk}")
            pages.update(range(start, end + 1))
        else:
            page = int(chunk)
            if page < 1 or page > total:
                raise ValueError(f"Page out of bounds: {chunk}")
            pages.add(page)
    if not pages:
        raise ValueError("Empty range")
    return sorted(pages)


def merge_pdfs(pdf_paths: List[str], output_path: str) -> int:
    """Merge several PDFs into one. Returns the total page count."""
    writer = PdfWriter()
    total = 0
    for path in pdf_paths:
        reader = PdfReader(str(path))
        for page in reader.pages:
            writer.add_page(page)
        total += len(reader.pages)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        writer.write(f)
    return total


def split_pdf(
    pdf_path: str,
    output_dir: str,
    mode: str = "all",
    value: str = "",
) -> List[str]:
    """Split a PDF. Modes: 'all' (per page), 'range' (one merged PDF of
    the selected pages), 'chunk' (blocs of N pages).

    Returns the list of created file paths.
    """
    reader = PdfReader(str(pdf_path))
    total = len(reader.pages)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    stem = Path(pdf_path).stem

    created: List[str] = []

    def write_pages(pages, name: str):
        writer = PdfWriter()
        for page in pages:
            writer.add_page(page)
        target = out / f"{name}.pdf"
        with open(target, "wb") as f:
            writer.write(f)
        created.append(str(target))

    if mode == "all":
        for i, page in enumerate(reader.pages, start=1):
            write_pages([page], f"{stem}_page_{i}")
    elif mode == "range":
        pages_idx = parse_page_range(value, total)
        selected = [reader.pages[i - 1] for i in pages_idx]
        contiguous = pages_idx == list(
            range(pages_idx[0], pages_idx[-1] + 1))
        if contiguous or len(pages_idx) > 6:
            span = f"{pages_idx[0]}-{pages_idx[-1]}"
        else:
            span = "_".join(str(i) for i in pages_idx)
        write_pages(selected, f"{stem}_pages_{span}")
    elif mode == "chunk":
        n = int(value)
        if n < 1:
            raise ValueError("Chunk size must be >= 1")
        part = 1
        for start in range(0, total, n):
            block = reader.pages[start : start + n]
            first, last = start + 1, min(start + n, total)
            write_pages(block, f"{stem}_part_{part}_p{first}-{last}")
            part += 1
    else:
        raise ValueError(f"Unknown mode: {mode}")

    return created


def remove_metadata(pdf_path: str, output_path: str) -> Dict[str, str]:
    """Rewrite a PDF without any metadata. Returns the removed fields."""
    reader = PdfReader(str(pdf_path))
    metadata = reader.metadata or {}
    removed = {str(k): str(v) for k, v in metadata.items()}

    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    # Blank out all fields, including the writer's own Producer stamp.
    writer.add_metadata({"/Producer": "", "/Creator": ""})

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        writer.write(f)
    return removed


def default_output_dir(source_paths: List[str], suffix: str = "") -> str:
    """Suggest an output folder next to the first source file."""
    first = Path(source_paths[0]) if source_paths else Path.cwd()
    name = f"{first.stem}{suffix}" if suffix else first.stem
    return str(first.parent / name)
