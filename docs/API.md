# API Reference

PDF Toolkit exposes two main classes, importable from the package root:

```python
from pdftoolkit import PDFTextExtractor, TextCleanerExporter
```

---

## `PDFTextExtractor`

Extracts text and images from PDF files using three methods: `pdftotext` (layout), PyPDF2 and Tesseract OCR.

### `PDFTextExtractor(output_dir="extracted_content")`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `output_dir` | `str` | `"extracted_content"` | Directory where results are written |

### Methods

#### `check_dependencies() -> Dict[str, bool]`
Returns the availability of each external dependency:
`pdfimages`, `tesseract`, `pdftotext`, `python`, `pillow`, `pypdf2`.

#### `process_pdf(pdf_path, languages="fra+eng", include_ocr=True, save_images=False) -> Dict`
Processes a full PDF. Raises `FileNotFoundError` if the file does not exist.

Returns a dictionary:

| Key | Type | Description |
|---|---|---|
| `pdf_name` | `str` | File name |
| `direct_text` | `str` | Text from `pdftotext` (layout preserved) |
| `pypdf2_text` | `str` | Text from PyPDF2, paginated |
| `ocr_text` | `str` | Text from OCR on extracted images |
| `pages` | `list` | One entry per OCR'd image (`page_number`, `text`, `image_file`) |
| `images` | `list` | Saved image paths (only if `save_images=True`) |
| `errors` | `list` | Errors encountered |

| Parameter | Description |
|---|---|
| `languages` | Tesseract language codes, e.g. `"fra+eng"` |
| `include_ocr` | Set to `False` to skip image extraction + OCR (much faster) |
| `save_images` | Save extracted images into `<output_dir>/images/` |

#### `save_results(result, output_format="both")`
Writes `"<name>_extracted.txt"` and/or `"<name>_extracted.json"` into `output_dir`.
`output_format`: `"txt"`, `"json"` or `"both"`.

#### `extract_summary(result) -> str`
Human-readable summary of the extraction counts.

---

## `TextCleanerExporter`

Cleans extracted text (stamps, table noise, OCR mistakes) and exports it.

### Attributes

- `stamp_patterns` — regexes treated as stamps (CONFIDENTIEL, URGENT, all-caps lines, dates, times...)
- `table_noise` — regexes for table separators and borders

You can append your own patterns before cleaning:

```python
cleaner.stamp_patterns.append(r"DRAFT")
```

### Methods

#### `clean_text(text: str) -> str`
Filters out stamp lines, table noise and short symbol-only lines, then cleans each remaining line.

#### `clean_line(line: str) -> str`
Normalises characters/spaces and applies OCR corrections (`"Ia"` → `"la"`, `"deI"` → `"de"`, `"pour In"` → `"pour un"`...).

#### `extract_from_file(file_path: str) -> str`
Reads a text file; if it contains an OCR section header (`=== TEXTE OCR ===` / `=== OCR TEXT ===`), only that section is cleaned.

#### `create_clean_text_file(input_path, output_path) -> str`
Writes the cleaned text to a file, returns the cleaned text.

#### `create_pdf_from_text(text, output_path)`
Creates a paginated A4 PDF from text (uses DejaVu font when available for French accents). Requires `reportlab`.

#### `create_word_from_text(text, output_path)`
Creates a `.docx` document. Requires `python-docx`.

#### `process(input_path, output_dir, formats=None) -> str`
Full pipeline: clean the input file and export in one call.
`formats`: subset of `["txt", "pdf", "docx"]` (default: all three).
Returns the path of the cleaned TXT file.

---

## Exceptions

| Exception | Raised by | Meaning |
|---|---|---|
| `FileNotFoundError` | `process_pdf` | PDF file does not exist |
| `ImportError` | exports | Missing optional dependency (message explains the `pip install` command) |
