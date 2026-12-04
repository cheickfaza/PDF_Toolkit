<div align="center">

# 🧰 PDF Toolkit

**The free & open-source PDF toolbox — extract, clean and convert PDFs, including scanned ones.**

Extract text with OCR • Clean stamps & noise • Export to PDF / Word / TXT / JSON • **100% offline**

[English] | [**Français**](README.fr.md)

[![CI](https://github.com/cheickfaza/PDF_Toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/cheickfaza/PDF_Toolkit/actions/workflows/ci.yml)
[![Download EXE](https://img.shields.io/badge/download-.exe-E5484D.svg)](https://github.com/cheickfaza/PDF_Toolkit/releases/latest)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-db61a2.svg)](https://github.com/sponsors/cheickfaza)

</div>

---

## 💸 Stop paying for PDF tools

Most people pay monthly subscriptions for features they use a few times a month.
PDF Toolkit does the job **for free, forever, and fully offline** — your documents never leave your computer.

| | PDF Toolkit | Adobe Acrobat Pro | Smallpdf | iLovePDF Premium |
|---|---|---|---|---|
| **Price** | **Free (MIT)** | ≈ $240/yr | ≈ $96/yr | ≈ $48/yr |
| **OCR on scanned PDFs** | ✅ | ✅ | ✅ | ✅ |
| **Remove stamps & noise** | ✅ automatic | ❌ | ❌ | ❌ |
| **Export Word / TXT / JSON** | ✅ | ✅ | ✅ | Partial |
| **Works offline** | ✅ | ❌ (account required) | ❌ (web) | ❌ (web) |
| **Your files stay private** | ✅ | ❌ cloud | ❌ cloud | ❌ cloud |
| **Batch processing** | ✅ | ✅ | Limited | ✅ |

*Prices are approximate public list prices, subject to change.*

---

## 🖥️ Desktop app — no Python needed

Prefer a simple window over a terminal? Download the standalone Windows app:

<div align="center">

[![Download PDF_Toolkit.exe](https://img.shields.io/badge/⬇_Download-PDF_Toolkit.exe-E5484D?style=for-the-badge)](https://github.com/cheickfaza/PDF_Toolkit/releases/latest)

<img src="docs/screenshot.svg" alt="PDF Toolkit desktop application" width="720">

</div>

1. Go to the [Releases page](https://github.com/cheickfaza/PDF_Toolkit/releases/latest) and download `PDF_Toolkit-<version>-Windows-x64.exe`
2. Double-click and run — no Python, no installation
3. If SmartScreen shows a warning, click **More info → Run anyway** (unsigned open-source build)

Inside the app: **Extract text** (with OCR), **Merge PDFs**, **Split PDF** (per page / range / N-page blocks), **Clean & convert** (TXT / PDF / Word), **Remove metadata** — with a French/English switch and a dark, modern interface.

---

## ✨ Features

- 🔍 **Three extraction methods combined** — `pdftotext` (layout-aware), PyPDF2 and Tesseract OCR, so even scanned documents are readable again
- 🧹 **Smart cleaning** — automatically removes stamps (CONFIDENTIEL, URGENT, APPROUVÉ...), table noise, dates/times and fixes common OCR mistakes in French
- 🌍 **Multilingual OCR** — French + English by default, any Tesseract language pack works
- 📤 **Multiple exports** — TXT, JSON, PDF and Word (.docx)
- 🖥️ **Modern CLI** — `pdftoolkit extract`, `pdftoolkit clean`, `pdftoolkit info`
- 🐍 **Python API** — import and use in your own scripts
- 🔒 **Privacy first** — no account, no cloud, no upload. Everything runs on your machine
- ⚖️ **MIT licensed** — free for personal and commercial use

---

## 🚀 Quick start

```bash
# Install (PyPI release coming soon — for now, install straight from GitHub)
pip install "git+https://github.com/cheickfaza/PDF_Toolkit.git"

# System dependencies (Linux/Debian)
sudo apt-get install -y poppler-utils tesseract-ocr tesseract-ocr-fra
```

> **Windows / macOS:** install [poppler](https://poppler.freedesktop.org/) and [tesseract](https://github.com/tesseract-ocr/tesseract) with your favourite package manager (`choco`, `brew`...). Linux is fully supported out of the box.

### Extract a PDF (with OCR)

```bash
pdftoolkit extract document.pdf              # TXT + JSON output
pdftoolkit extract scan.pdf -l fra+eng       # choose OCR languages
pdftoolkit extract doc.pdf --save-images     # also save extracted images
```

### Clean extracted text & export

```bash
pdftoolkit clean extracted.txt               # TXT + PDF + Word
pdftoolkit clean extracted.txt --formats txt,pdf
```

### Check your setup

```bash
pdftoolkit info
```

---

## 🐍 Use as a Python library

```python
from pdftoolkit import PDFTextExtractor, TextCleanerExporter

# 1. Extract text from a PDF
extractor = PDFTextExtractor("output")
result = extractor.process_pdf("document.pdf", languages="fra+eng")

# 2. Clean it and export to TXT, PDF and Word
cleaner = TextCleanerExporter()
cleaned = cleaner.clean_text(result["direct_text"])
cleaner.create_pdf_from_text(cleaned, "clean_document.pdf")
cleaner.create_word_from_text(cleaned, "clean_document.docx")
```

---

## ⚙️ How it works

```mermaid
flowchart LR
    A[📄 PDF file] --> B[Extract]
    B --> C[pdftotext]
    B --> D[PyPDF2]
    B --> E[Tesseract OCR]
    C --> F[🧹 Smart cleaning]
    D --> F
    E --> F
    F --> G[TXT]
    F --> H[PDF]
    F --> I[Word]
    F --> J[JSON]
```

---

## 🗺️ Roadmap

- [x] Multi-method text extraction with OCR
- [x] Smart stamp & noise cleaning
- [x] Export to TXT / JSON / PDF / Word
- [x] Unified CLI (`pdftoolkit`)
- [x] CI with automated tests
- [x] Windows .exe desktop app (built automatically, see [Releases](https://github.com/cheickfaza/PDF_Toolkit/releases/latest))
- [x] Merge & split PDFs (desktop app)
- [ ] Compress PDFs
- [ ] Watermarking
- [ ] Web UI (local, offline)
- [ ] Publish to PyPI (`pip install pdftoolkit`)
- [ ] macOS one-click installer

💡 **Want to help?** Pick an item from the roadmap — [good first issues](https://github.com/cheickfaza/PDF_Toolkit/issues?q=label%3A%22good+first+issue%22) are labelled.

---

## ❓ FAQ

**Is it really free? What's the catch?**
No catch. MIT license: use it at work, sell your own product with it, whatever. If it saves you money, a ⭐ or a [sponsorship](https://github.com/sponsors/cheickfaza) keeps development going.

**How is this different from other PDF libraries (pdfplumber, PyMuPDF...)?**
Those are libraries for developers. PDF Toolkit is an **end-to-end pipeline**: extraction + OCR + intelligent cleaning + multi-format export, with a ready-to-use CLI. You can also use it as a library.

**My scanned PDF gives empty text — why?**
Make sure Tesseract is installed with the right language pack (`tesseract-ocr-fra` for French). Run `pdftoolkit info` to diagnose.

**Is my data safe?**
Yes. Nothing is uploaded anywhere: everything runs locally on your machine.

---

## 🤝 Contributing

Contributions are very welcome! See [CONTRIBUTING.md](CONTRIBUTING.md). Ideas:

- Improve the cleaning rules (add a language!)
- Add merge/split/compress modules
- Improve documentation

## 📄 License

[MIT](LICENSE) — free for personal and commercial use.

## 🛟 Support

- 🐛 [Open an issue](https://github.com/cheickfaza/PDF_Toolkit/issues) for bugs and feature requests
- ⭐ Star the repo if it's useful to you — that's what keeps it alive

---

<div align="center">

**If PDF Toolkit saved you money, leave a ⭐ — it helps others discover it.**

[↑ Back to top](#-pdf-toolkit)

</div>
