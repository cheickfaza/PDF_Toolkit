"""PagesMixin: shared page helpers (cards, pickers, progress, log)."""

import queue
from pathlib import Path
from tkinter import filedialog

import customtkinter as ctk

import i18n
import pdf_ops
from app_common import (
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_BORDER,
    COLOR_CARD,
    COLOR_CARD_HOVER,
    COLOR_ERROR,
    COLOR_LOG_BG,
    COLOR_LOG_FG,
    COLOR_MUTED,
    COLOR_SUCCESS,
    COLOR_TEXT,
    TOOL_ORDER,
)


class PagesMixin:
    """Reusable building blocks shared by every tool page."""

    # ------------------------------------------------------------ helpers
    def _page_title(self, parent, key):
        ctk.CTkLabel(
            parent,
            text=i18n.t(self.lang, f"{key}_title"),
            font=self.font_title,
            text_color=COLOR_TEXT,
            anchor="w",
        ).pack(fill="x")
        ctk.CTkLabel(
            parent,
            text=i18n.t(self.lang, f"{key}_desc"),
            font=self.font_subtitle,
            text_color=COLOR_MUTED,
            wraplength=780,
            justify="left",
            anchor="w",
        ).pack(fill="x", pady=(2, 14))

    def _card(self, parent) -> ctk.CTkFrame:
        return ctk.CTkFrame(parent, fg_color=COLOR_CARD, corner_radius=16,
                            border_width=1, border_color=COLOR_BORDER)

    def _file_card(self, parent, button_text: str, txt_mode: bool = False):
        """Card with a file picker and the current selection summary."""
        card = self._card(parent)
        card.pack(fill="x", pady=(0, 12))
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=18, pady=16)

        btn = ctk.CTkButton(
            inner,
            text=button_text,
            height=56,
            corner_radius=12,
            font=ctk.CTkFont(family=self._family, size=14, weight="bold"),
            fg_color=COLOR_CARD_HOVER,
            hover_color=COLOR_BORDER,
            text_color=COLOR_TEXT,
            border_width=1,
            border_color=COLOR_BORDER,
            command=lambda: self._pick_files(txt_mode),
        )
        btn.pack(fill="x")
        self.files_label = ctk.CTkLabel(
            inner,
            text=i18n.t(self.lang, "no_files"),
            font=self.font_body,
            text_color=COLOR_MUTED,
            anchor="w",
            justify="left",
            wraplength=760,
        )
        self.files_label.pack(fill="x", pady=(10, 0))
        return card, inner

    def _pick_files(self, txt_mode: bool):
        if txt_mode:
            path = filedialog.askopenfilename(
                title=i18n.t(self.lang, "choose_txt_file"),
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            )
            files = [path] if path else []
        else:
            files = list(
                filedialog.askopenfilenames(
                    title=i18n.t(self.lang, "choose_pdf_files"),
                    filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
                )
            )
        if files:
            self.selected_files = files
            self._refresh_files_summary()
            if self.current_tool in ("extract", "split", "meta"):
                self.output_var.set(
                    pdf_ops.default_output_dir(
                        files, {"extract": "_text", "split": "_split",
                                "meta": "_nometa"}.get(self.current_tool, "")
                    )
                )
            elif self.current_tool == "clean":
                self.output_var.set(
                    pdf_ops.default_output_dir(files, "_clean"))

    def _refresh_files_summary(self):
        n = len(self.selected_files)
        if n == 0:
            self.files_label.configure(
                text=i18n.t(self.lang, "no_files"), text_color=COLOR_MUTED
            )
        else:
            names = "\n".join(
                "  - " + Path(f).name for f in self.selected_files[:8])
            if n > 8:
                names += f"\n  ... (+{n - 8})"
            self.files_label.configure(
                text=i18n.t(self.lang, "files_selected", n=n) + "\n" + names,
                text_color=COLOR_TEXT,
            )
        if self.current_tool == "merge":
            self._refresh_merge_rows()

    def _output_card(self, parent):
        card = self._card(parent)
        card.pack(fill="x", pady=(0, 12))
        row = ctk.CTkFrame(card, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=14)
        ctk.CTkLabel(row, text=i18n.t(self.lang, "output_label"),
                     font=self.font_body,
                     text_color=COLOR_MUTED).pack(side="left")
        self.output_entry = ctk.CTkEntry(
            row, font=self.font_body, height=36, corner_radius=10,
            fg_color=COLOR_LOG_BG, border_color=COLOR_BORDER, width=420,
            textvariable=self.output_var,
        )
        self.output_entry.pack(side="right", padx=(12, 8), fill="x",
                               expand=True)
        ctk.CTkButton(
            row, text=i18n.t(self.lang, "browse"), width=96, height=36,
            corner_radius=10, font=self.font_small,
            fg_color=COLOR_CARD_HOVER, hover_color=COLOR_BORDER,
            command=self._pick_output_dir,
        ).pack(side="right")

    def _pick_output_dir(self):
        initial = self.output_var.get().strip() or str(Path.home())
        folder = filedialog.askdirectory(initialdir=initial)
        if folder:
            self.output_var.set(folder)

    def _action_row(self, parent):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(2, 12))
        self.run_button = ctk.CTkButton(
            row, text=i18n.t(self.lang, "run"), height=46, corner_radius=12,
            font=ctk.CTkFont(family=self._family, size=15, weight="bold"),
            fg_color=COLOR_ACCENT, hover_color=COLOR_ACCENT_HOVER,
            command=self._on_run,
        )
        self.run_button.pack(side="left", fill="x", expand=True)
        self.reset_button = ctk.CTkButton(
            row, text=i18n.t(self.lang, "clear"), width=120, height=46,
            corner_radius=12, font=self.font_body,
            fg_color="transparent", border_width=1,
            border_color=COLOR_BORDER,
            hover_color=COLOR_CARD_HOVER,
            command=self._reset_page,
        )
        self.reset_button.pack(side="left", padx=(12, 0))

    def _progress_and_log(self, parent):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(0, 10))
        self.progress = ctk.CTkProgressBar(
            row, height=8, corner_radius=4,
            progress_color=COLOR_ACCENT, fg_color=COLOR_BORDER,
        )
        self.progress.pack(side="left", fill="x", expand=True)
        self.progress.set(0)
        self.open_folder_button = ctk.CTkButton(
            row, text=i18n.t(self.lang, "open_folder"), width=130, height=30,
            corner_radius=8, font=self.font_small,
            fg_color="transparent", border_width=1,
            border_color=COLOR_BORDER,
            hover_color=COLOR_CARD_HOVER, text_color=COLOR_SUCCESS,
            state="disabled", command=self._on_open_folder,
        )
        self.open_folder_button.pack(side="left", padx=(12, 0))

        self.status_label = ctk.CTkLabel(
            parent, text="", font=self.font_body, text_color=COLOR_MUTED,
            anchor="w", wraplength=760, justify="left",
        )
        self.status_label.pack(fill="x", pady=(0, 6))

        self.log_box = ctk.CTkTextbox(
            parent, height=150, corner_radius=12, font=self.font_mono,
            fg_color=COLOR_LOG_BG, text_color=COLOR_LOG_FG,
            border_width=1, border_color=COLOR_BORDER,
        )
        self.log_box.pack(fill="x")
        self.log_box.tag_config("ok", foreground="#7ED9A0")
        self.log_box.tag_config("err", foreground=COLOR_ERROR)
        self.log_box.tag_config("dim", foreground=COLOR_MUTED)
        self._log(i18n.t(self.lang, "log_ready"), "dim")

    def _log(self, message: str, kind: str = "info"):
        if not hasattr(self, "log_box") or not self.log_box.winfo_exists():
            return
        self.log_box.insert("end", message + "\n", kind)
        self.log_box.see("end")

    def _set_status(self, text: str, color: str = COLOR_MUTED):
        if hasattr(self, "status_label") and self.status_label.winfo_exists():
            self.status_label.configure(text=text, text_color=color)

    def _set_progress(self, value: float):
        if hasattr(self, "progress") and self.progress.winfo_exists():
            self.progress.set(value)

    def _on_open_folder(self):
        from app_common import open_path

        if self.output_dir:
            open_path(self.output_dir)

    # --------------------------------------------- thread-safe UI updates
    def _ui(self, fn, *args):
        """Schedule a UI call from a worker thread (thread-safe)."""
        self._ui_queue.put((fn, args))

    def _poll_ui_queue(self):
        """Execute queued UI updates on the main thread."""
        try:
            while True:
                fn, args = self._ui_queue.get_nowait()
                try:
                    fn(*args)
                except Exception:
                    pass
        except queue.Empty:
            pass
        self.after(60, self._poll_ui_queue)

    # -------------------------------------------------------------- pages
    def show_tool(self, key: str):
        if self._busy:
            return
        self.current_tool = key
        for name, btn in self._nav_buttons.items():
            active = name == key
            btn.configure(
                fg_color=COLOR_CARD_HOVER if active else "transparent",
                text_color=COLOR_TEXT if active else COLOR_MUTED,
                font=ctk.CTkFont(family=self._family, size=13,
                                 weight="bold" if active else "normal"),
            )
        for widget in self.content.winfo_children():
            widget.destroy()

        page = ctk.CTkFrame(self.content, fg_color="transparent")
        page.grid(row=0, column=0, sticky="nsew")
        page.grid_columnconfigure(0, weight=1)

        builder = {
            "extract": self._build_extract,
            "merge": self._build_merge,
            "split": self._build_split,
            "clean": self._build_clean,
            "meta": self._build_meta,
            "about": self._build_about,
        }[key]
        builder(page)
