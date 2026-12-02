"""Shared constants, palette and helpers for the PDF Toolkit desktop app."""

from __future__ import annotations

import os
import platform
import subprocess
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent

if getattr(sys, "frozen", False):
    BASE_DIR = Path(getattr(sys, "_MEIPASS", APP_DIR))
else:
    BASE_DIR = APP_DIR
    REPO_ROOT = APP_DIR.parent
    for _p in (str(REPO_ROOT), str(APP_DIR)):
        if _p not in sys.path:
            sys.path.insert(0, _p)

try:
    from PIL import Image, ImageTk

    PIL_OK = True
except ImportError:
    PIL_OK = False
    Image = None
    ImageTk = None

REPO_URL = "https://github.com/cheickfaza/PDF_Toolkit"
RELEASES_URL = f"{REPO_URL}/releases/latest"

# ------------------------------------------------------------------ palette
COLOR_BG = "#12141C"
COLOR_SIDEBAR = "#171A24"
COLOR_CARD = "#1B1F2C"
COLOR_CARD_HOVER = "#232937"
COLOR_BORDER = "#2A3040"
COLOR_ACCENT = "#E5484D"
COLOR_ACCENT_HOVER = "#C53A41"
COLOR_SUCCESS = "#2EA05C"
COLOR_TEXT = "#E8EBF2"
COLOR_MUTED = "#9AA3B5"
COLOR_LOG_BG = "#10131B"
COLOR_LOG_FG = "#C8D0E0"
COLOR_ERROR = "#F2727B"

TOOL_ORDER = ["extract", "merge", "split", "clean", "meta"]


def open_path(path: str):
    """Open a folder or file with the system default application."""
    try:
        if platform.system() == "Windows":
            os.startfile(path)  # type: ignore[attr-defined]
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception:
        pass


def asset(name: str) -> Path:
    """Return the path of a bundled asset file."""
    return BASE_DIR / "assets" / name
