# Tutorial: From scanned PDF to clean, reusable documents

This tutorial walks through the two-step pipeline: **extract → clean & export**.

## Step 0 — Install

```bash
pip install "git+https://github.com/cheickfaza/PDF_Toolkit.git"
sudo apt-get install -y poppler-utils tesseract-ocr tesseract-ocr-fra
pdftoolkit info   # everything should say OK
```

If a dependency shows `MISSING`, install it (see the command printed by `info`).

## Step 1 — Extract the text

```bash
pdftoolkit extract my_document.pdf -o output
```

What happens:

1. `pdftotext` reads the text layer (fast, layout preserved);
2. PyPDF2 provides a second, paginated extraction;
3. embedded images are extracted and OCR'd with Tesseract (French + English by default).

Output files in `output/`:

- `my_document_extracted.txt` — all three text sources, clearly separated;
- `my_document_extracted.json` — the same data, structured (great for scripts).

### Useful options

```bash
pdftoolkit extract scan.pdf -l fra+eng+spa     # more OCR languages
pdftoolkit extract doc.pdf --save-images       # keep extracted images
pdftoolkit extract doc.pdf --no-ocr            # text layer only (fast)
```

## Step 2 — Clean and export

```bash
pdftoolkit clean output/my_document_extracted.txt -o final
```

The cleaner automatically removes:

- stamps: `CONFIDENTIEL`, `URGENT`, `APPROUVÉ`, `VALIDÉ`...;
- all-caps-only lines, dates (`12/05/2024`) and times (`14:30`);
- table borders and separator lines;
- common French OCR mistakes (`Ia` → `la`, `pour In` → `pour un`).

Exports in `final/`:

| File | Content |
|---|---|
| `my_document_extracted_cleaned.txt` | Clean plain text |
| `my_document_extracted_cleaned.pdf` | Paginated A4 PDF |
| `my_document_extracted_cleaned.docx` | Word document |

Only want some formats?

```bash
pdftoolkit clean extracted.txt --formats txt,pdf
```

## Step 3 — Automate (Python)

```python
from pdftoolkit import PDFTextExtractor, TextCleanerExporter

extractor = PDFTextExtractor("output")
result = extractor.process_pdf("my_document.pdf", languages="fra+eng")

cleaner = TextCleanerExporter()
cleaned = cleaner.clean_text(result["direct_text"])
cleaner.create_word_from_text(cleaned, "my_document.docx")
```

## Bonus — Custom cleaning rules

Keep a stamp that matters to you, or add your organisation's own stamps:

```python
from pdftoolkit import TextCleanerExporter

cleaner = TextCleanerExporter()
cleaner.stamp_patterns.append(r"INTERNAL USE ONLY")
text = cleaner.clean_text(raw_text)
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| `Missing dependencies: tesseract` | `sudo apt-get install -y tesseract-ocr` |
| Scanned PDF → empty text | Check `pdftoolkit info`; install `tesseract-ocr-fra` for French |
| Accented characters look wrong in the PDF export | Install the DejaVu font, or use the Word export |
| OCR is slow | Add `--no-ocr` if your PDF already has a text layer |
