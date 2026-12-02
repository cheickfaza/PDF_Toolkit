"""
PDF Toolkit - Free and open-source PDF toolbox.

Extract, clean and convert PDF documents (including scanned ones)
with OCR support, then export to PDF, Word, TXT and JSON.

100% offline: your documents never leave your machine.
"""

__version__ = "1.0.0"
__author__ = "Cheick Faza (AlphaRoot)"

from .extractor import PDFTextExtractor
from .cleaner import TextCleanerExporter

__all__ = ["PDFTextExtractor", "TextCleanerExporter", "__version__"]
