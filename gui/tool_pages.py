"""ToolPagesMixin: builders of the six tool pages."""

import webbrowser
from pathlib import Path
from tkinter import filedialog

import customtkinter as ctk

import i18n
import pdf_ops
from app_common import (
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_BORDER,
    COLOR_CARD_HOVER,
    COLOR_ERROR,
    COLOR_LOG_BG,
    COLOR_MUTED,
    COLOR_TEXT,
    RELEASES_URL,
    REPO_URL,
    Image,
    PIL_OK,
    asset,
)


class ToolPagesMixin:
    """One builder method per page of the application."""

    # ------------------------------------------------------- extract page
    def _build_extract(self, page):
        self._page_title(page, "extract")
        self._file_card(page, i18n.t(self.lang, "choose_pdf_files"))
        self._output_card(page)

        tools = pdf_ops.find_external_tools()
        card = self._card(page)
        card.pack(fill="x", pady=(0, 12))
        row = ctk.CTkFrame(card, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=14)

        left = ctk.CTkFrame(row, fg_color="transparent")
        left.pack(side="left", fill="both", expand=True)
        self.ocr_switch = ctk.CTkSwitch(
            left, text=i18n.t(self.lang, "extract_ocr"),
            font=self.font_body, progress_color=COLOR_ACCENT,
            text_color=COLOR_TEXT,
        )
        self.ocr_switch.pack(anchor="w")
        if not (tools["tesseract"] and tools["pdfimages"]):
            ctk.CTkLabel(
                left, text=i18n.t(self.lang, "extract_ocr_off"),
                font=self.font_small, text_color=COLOR_MUTED,
                anchor="w", wraplength=380, justify="left",
            ).pack(anchor="w", pady=(4, 0))
        self.ocr_lang_entry = ctk.CTkEntry(
            left, width=160, height=32, corner_radius=8,
            fg_color=COLOR_LOG_BG, border_color=COLOR_BORDER,
        )
        self.ocr_lang_entry.insert(0, "fra+eng")
        self.ocr_lang_entry.pack(anchor="w", pady=(8, 0))

        right = ctk.CTkFrame(row, fg_color="transparent")
        right.pack(side="right", fill="y")
        ctk.CTkLabel(right, text=i18n.t(self.lang, "extract_format"),
                     font=self.font_body,
                     text_color=COLOR_MUTED).pack(anchor="w")
        self.fmt_seg = ctk.CTkSegmentedButton(
            right, values=["TXT", "JSON", "TXT+JSON"], font=self.font_small,
            selected_color=COLOR_ACCENT,
            selected_hover_color=COLOR_ACCENT_HOVER,
            fg_color=COLOR_CARD_HOVER, unselected_color=COLOR_CARD_HOVER,
            unselected_hover_color=COLOR_BORDER, text_color=COLOR_TEXT,
        )
        self.fmt_seg.set("TXT")
        self.fmt_seg.pack(anchor="w", pady=(6, 0))
        ctk.CTkLabel(
            right,
            text=i18n.t(self.lang,
                        "extract_poppler_ok" if tools["pdftotext"]
                        else "extract_poppler_off"),
            font=self.font_small, text_color=COLOR_MUTED,
        ).pack(anchor="w", pady=(10, 0))

        self._action_row(page)
        self._progress_and_log(page)

    # --------------------------------------------------------- merge page
    def _build_merge(self, page):
        self._page_title(page, "merge")
        card = self._card(page)
        card.pack(fill="both", expand=True, pady=(0, 12))
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=18, pady=14)

        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x")
        ctk.CTkButton(
            top, text=i18n.t(self.lang, "add_pdfs"), width=180, height=42,
            corner_radius=10,
            font=ctk.CTkFont(family=self._family, size=14, weight="bold"),
            fg_color=COLOR_ACCENT, hover_color=COLOR_ACCENT_HOVER,
            command=self._merge_add,
        ).pack(side="left")
        ctk.CTkLabel(top, text=i18n.t(self.lang, "merge_hint"),
                     font=self.font_small,
                     text_color=COLOR_MUTED).pack(side="left", padx=14)

        self.merge_list = ctk.CTkScrollableFrame(
            inner, fg_color=COLOR_LOG_BG, corner_radius=10, height=220,
        )
        self.merge_list.pack(fill="both", expand=True, pady=(12, 0))
        self._refresh_merge_rows()

        self._action_row(page)
        self._progress_and_log(page)

    def _merge_add(self):
        files = list(filedialog.askopenfilenames(
            title=i18n.t(self.lang, "choose_pdf_files"),
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        ))
        for f in files:
            if f not in self.selected_files:
                self.selected_files.append(f)
        self._refresh_merge_rows()

    def _refresh_merge_rows(self):
        if not hasattr(self, "merge_list"):
            return
        for w in self.merge_list.winfo_children():
            w.destroy()
        if not self.selected_files:
            ctk.CTkLabel(
                self.merge_list, text=i18n.t(self.lang, "no_files"),
                font=self.font_body, text_color=COLOR_MUTED,
            ).pack(pady=24)
            return
        for idx, path in enumerate(self.selected_files):
            row = ctk.CTkFrame(self.merge_list, fg_color="transparent")
            row.pack(fill="x", pady=3, padx=6)
            ctk.CTkLabel(row, text=f"{idx + 1}.  {Path(path).name}",
                         font=self.font_body, text_color=COLOR_TEXT,
                         anchor="w").pack(side="left", padx=(6, 0))
            ctk.CTkButton(row, text="\u2193", width=30, height=26,
                          corner_radius=6, font=self.font_small,
                          fg_color=COLOR_CARD_HOVER, hover_color=COLOR_BORDER,
                          command=lambda i=idx: self._merge_move(i, +1)
                          ).pack(side="right", padx=3, pady=4)
            ctk.CTkButton(row, text="\u2191", width=30, height=26,
                          corner_radius=6, font=self.font_small,
                          fg_color=COLOR_CARD_HOVER, hover_color=COLOR_BORDER,
                          command=lambda i=idx: self._merge_move(i, -1)
                          ).pack(side="right", padx=3, pady=4)
            ctk.CTkButton(row, text="\u00d7", width=30, height=26,
                          corner_radius=6, font=self.font_small,
                          fg_color=COLOR_CARD_HOVER, hover_color=COLOR_BORDER,
                          text_color=COLOR_ERROR,
                          command=lambda i=idx: self._merge_remove(i)
                          ).pack(side="right", padx=3, pady=4)

    def _merge_move(self, index: int, delta: int):
        new = index + delta
        files = self.selected_files
        if 0 <= index < len(files) and 0 <= new < len(files):
            files[index], files[new] = files[new], files[index]
            self._refresh_merge_rows()

    def _merge_remove(self, index: int):
        if 0 <= index < len(self.selected_files):
            self.selected_files.pop(index)
            self._refresh_merge_rows()

    # --------------------------------------------------------- split page
    def _build_split(self, page):
        self._page_title(page, "split")
        self._file_card(page, i18n.t(self.lang, "choose_pdf_files"))
        self._output_card(page)

        card = self._card(page)
        card.pack(fill="x", pady=(0, 12))
        row = ctk.CTkFrame(card, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=14)
        ctk.CTkLabel(row, text=i18n.t(self.lang, "split_mode"),
                     font=self.font_body,
                     text_color=COLOR_MUTED).pack(side="left")
        self.split_mode_menu = ctk.CTkOptionMenu(
            row, values=[i18n.t(self.lang, "split_all"),
                         i18n.t(self.lang, "split_range"),
                         i18n.t(self.lang, "split_chunk")],
            font=self.font_body, height=36, width=230, corner_radius=10,
            fg_color=COLOR_CARD_HOVER, button_color=COLOR_BORDER,
            button_hover_color=COLOR_ACCENT, text_color=COLOR_TEXT,
            command=self._on_split_mode_change,
        )
        self.split_mode_menu.set(i18n.t(self.lang, "split_all"))
        self.split_mode_menu.pack(side="left", padx=(16, 0))
        ctk.CTkLabel(row, text=i18n.t(self.lang, "split_value"),
                     font=self.font_body,
                     text_color=COLOR_MUTED).pack(side="left", padx=(24, 0))
        self.split_value_entry = ctk.CTkEntry(
            row, width=180, height=36, corner_radius=10,
            fg_color=COLOR_LOG_BG, border_color=COLOR_BORDER,
            placeholder_text=i18n.t(self.lang, "split_range_ph"),
            state="disabled",
        )
        self.split_value_entry.pack(side="left", padx=(16, 0))

        self._action_row(page)
        self._progress_and_log(page)

    def _on_split_mode_change(self, choice: str):
        enabled = choice != i18n.t(self.lang, "split_all")
        placeholder = (i18n.t(self.lang, "split_range_ph")
                       if choice == i18n.t(self.lang, "split_range")
                       else i18n.t(self.lang, "split_chunk_ph"))
        self.split_value_entry.configure(
            state="normal" if enabled else "disabled",
            placeholder_text=placeholder,
        )

    # --------------------------------------------------------- clean page
    def _build_clean(self, page):
        self._page_title(page, "clean")
        self._file_card(page, i18n.t(self.lang, "choose_txt_file"),
                        txt_mode=True)
        self._output_card(page)

        card = self._card(page)
        card.pack(fill="x", pady=(0, 12))
        row = ctk.CTkFrame(card, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=14)
        ctk.CTkLabel(row, text=i18n.t(self.lang, "clean_formats"),
                     font=self.font_body,
                     text_color=COLOR_MUTED).pack(side="left")
        self.pdf_check = ctk.CTkCheckBox(
            row, text="PDF", font=self.font_body,
            checkmark_color=COLOR_ACCENT, text_color=COLOR_TEXT,
        )
        self.pdf_check.pack(side="left", padx=(20, 8))
        self.pdf_check.select()
        self.docx_check = ctk.CTkCheckBox(
            row, text="Word (DOCX)", font=self.font_body,
            checkmark_color=COLOR_ACCENT, text_color=COLOR_TEXT,
        )
        self.docx_check.pack(side="left", padx=8)

        self._action_row(page)
        self._progress_and_log(page)

    # ---------------------------------------------------------- meta page
    def _build_meta(self, page):
        self._page_title(page, "meta")
        self._file_card(page, i18n.t(self.lang, "choose_pdf_files"))
        self._output_card(page)
        self._action_row(page)
        self._progress_and_log(page)

    # --------------------------------------------------------- about page
    def _build_about(self, page):
        self._page_title(page, "about")
        card = self._card(page)
        card.pack(fill="both", expand=True)
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=28, pady=24)

        head = ctk.CTkFrame(inner, fg_color="transparent")
        head.pack(fill="x")
        png = asset("icon.png")
        if PIL_OK and png.exists():
            try:
                ctk.CTkLabel(
                    head,
                    image=ctk.CTkImage(light_image=Image.open(png),
                                       size=(64, 64)),
                    text="",
                ).pack(side="left", padx=(0, 18))
            except Exception:
                pass
        head_text = ctk.CTkFrame(head, fg_color="transparent")
        head_text.pack(side="left")
        ctk.CTkLabel(
            head_text, text=f"PDF Toolkit {self.version}",
            font=ctk.CTkFont(family=self._family, size=22, weight="bold"),
            text_color=COLOR_TEXT, anchor="w",
        ).pack(anchor="w")
        ctk.CTkLabel(head_text, text=i18n.t(self.lang, "tagline"),
                     font=self.font_subtitle, text_color=COLOR_MUTED,
                     anchor="w").pack(anchor="w")

        ctk.CTkLabel(
            inner, text=i18n.t(self.lang, "about_body"), font=self.font_body,
            text_color=COLOR_TEXT, wraplength=760, justify="left",
            anchor="w",
        ).pack(fill="x", pady=(20, 16))

        grid = ctk.CTkFrame(inner, fg_color="transparent")
        grid.pack(fill="x")
        rows = [
            (i18n.t(self.lang, "about_author"), "Cheick Faza (AlphaRoot)"),
            (i18n.t(self.lang, "about_license"), "MIT"),
            (i18n.t(self.lang, "about_version"), f"v{self.version}"),
        ]
        for i, (label, value) in enumerate(rows):
            ctk.CTkLabel(grid, text=label, font=self.font_body,
                         text_color=COLOR_MUTED).grid(
                row=i, column=0, sticky="w", pady=3)
            ctk.CTkLabel(grid, text=value, font=self.font_body,
                         text_color=COLOR_TEXT).grid(
                row=i, column=1, sticky="w", padx=16, pady=3)
        grid.grid_columnconfigure(1, weight=1)

        buttons = ctk.CTkFrame(inner, fg_color="transparent")
        buttons.pack(fill="x", pady=(22, 0))
        ctk.CTkButton(
            buttons, text=i18n.t(self.lang, "about_releases"), height=40,
            corner_radius=10, font=self.font_body,
            fg_color=COLOR_ACCENT, hover_color=COLOR_ACCENT_HOVER,
            command=lambda: webbrowser.open(RELEASES_URL),
        ).pack(side="left")
        ctk.CTkButton(
            buttons, text=i18n.t(self.lang, "about_github"), height=40,
            corner_radius=10, font=self.font_body,
            fg_color="transparent", border_width=1,
            border_color=COLOR_BORDER, hover_color=COLOR_CARD_HOVER,
            command=lambda: webbrowser.open(REPO_URL),
        ).pack(side="left", padx=12)
