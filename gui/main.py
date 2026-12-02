"""PDF Toolkit - Desktop application.

A modern, bilingual (FR/EN), 100% offline graphical interface for the
PDF Toolkit: extract text, merge, split, clean & convert, remove
metadata. No file ever leaves the computer.

Modules:
  app_common     shared palette, paths and small helpers
  window_frame   window shell: sidebar, top bar, footer, language switch
  pages          shared page helpers (cards, pickers, progress, log)
  tool_pages     the six tool pages
  workers        background processing threads
"""

from __future__ import annotations

import queue
import sys
from pathlib import Path

import customtkinter as ctk

APP_DIR = Path(__file__).resolve().parent
if not getattr(sys, "frozen", False):
    for _p in (str(APP_DIR.parent), str(APP_DIR)):
        if _p not in sys.path:
            sys.path.insert(0, _p)

import app_common  # noqa: E402
import i18n  # noqa: E402
from app_common import COLOR_BG, BASE_DIR  # noqa: E402

from pdftoolkit import __version__  # noqa: E402

from window_frame import WindowMixin  # noqa: E402
from pages import PagesMixin  # noqa: E402
from tool_pages import ToolPagesMixin  # noqa: E402
from workers import WorkersMixin  # noqa: E402


class PDFToolkitApp(PagesMixin, ToolPagesMixin, WorkersMixin, WindowMixin,
                    ctk.CTk):
    """Main application window."""

    version = __version__

    def __init__(self):
        super().__init__()

        self.lang = "fr"
        self.current_tool = "extract"
        self.selected_files: list[str] = []
        self.output_dir: str = ""
        self.output_var = ctk.StringVar(value="")
        self._nav_buttons: dict[str, ctk.CTkButton] = {}
        self._icon_ref = None
        self._busy = False
        self._ui_queue: "queue.Queue" = queue.Queue()

        ctk.set_appearance_mode("dark")
        self.title(f"PDF Toolkit {__version__}")
        self.geometry("1180x760")
        self.minsize(1010, 660)
        self.configure(fg_color=COLOR_BG)
        self._set_window_icon()
        self._init_fonts()

        self._build_layout()
        self.show_tool("extract")
        self.after(60, self._poll_ui_queue)


def main():
    app = PDFToolkitApp()
    app.mainloop()


if __name__ == "__main__":
    main()
