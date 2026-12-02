"""WorkersMixin: background processing threads and result reporting."""

import json
import threading
from pathlib import Path
from tkinter import filedialog

import i18n
import pdf_ops
from app_common import COLOR_ERROR

from pdftoolkit.cleaner import TextCleanerExporter


class WorkersMixin:
    """Runs each tool in a background thread and reports back to the UI."""

    # ------------------------------------------------------------ run
    def _on_run(self):
        if self._busy:
            return
        tool = self.current_tool
        try:
            if tool == "extract":
                self._run_extract()
            elif tool == "merge":
                self._run_merge()
            elif tool == "split":
                self._run_split()
            elif tool == "clean":
                self._run_clean()
            elif tool == "meta":
                self._run_meta()
        except ValueError as exc:
            self._set_status(
                f"{i18n.t(self.lang, 'error')}: {exc}", COLOR_ERROR)
            self._log(f"[ERROR] {exc}", "err")

    def _start_busy(self):
        self._busy = True
        self.run_button.configure(
            state="disabled", text=i18n.t(self.lang, "running"))
        self.open_folder_button.configure(state="disabled")
        self._set_progress(0)

    def _end_busy(self):
        self._busy = False
        self.run_button.configure(state="normal",
                                  text=i18n.t(self.lang, "run"))

    def _finish_success(self, message: str, folder: str, count: int,
                        details: str = ""):
        self._end_busy()
        self.output_dir = folder
        self._set_progress(1)
        self._set_status(
            i18n.t(self.lang, "done", n=count) + " " + folder, COLOR_SUCCESS)
        self._log(message, "ok")
        if details:
            self._log(details, "dim")
        self.open_folder_button.configure(state="normal")

    def _fail(self, exc: Exception):
        self._end_busy()
        self._set_status(
            f"{i18n.t(self.lang, 'error')}: {exc}", COLOR_ERROR)
        self._log(f"[ERROR] {exc}", "err")
        self._set_progress(0)

    # ------------------------------------------------------- extract
    def _run_extract(self):
        files = list(self.selected_files)
        if not files:
            raise ValueError(i18n.t(self.lang, "err_no_pdf"))
        out_dir = self.output_var.get().strip() or pdf_ops.default_output_dir(
            files, "_text")
        ocr = bool(self.ocr_switch.get())
        languages = self.ocr_lang_entry.get().strip() or "fra+eng"
        fmt = self.fmt_seg.get()
        total = len(files)

        self._start_busy()
        self._log(f"Extracting {total} PDF(s) -> {out_dir}")

        def worker():
            try:
                created = 0
                pages_total = 0
                chars_total = 0
                ocr_used = False
                for i, pdf in enumerate(files, start=1):
                    self._ui(self._set_status,
                             i18n.t(self.lang, "progress_step", i=i, n=total))
                    text, info = pdf_ops.extract_text(
                        pdf, use_ocr=ocr, languages=languages)
                    pages_total += info["pages"]
                    chars_total += info["chars"]
                    ocr_used = ocr_used or info["used_ocr"]
                    base = Path(pdf).stem
                    Path(out_dir).mkdir(parents=True, exist_ok=True)
                    if "TXT" in fmt:
                        txt = Path(out_dir) / f"{base}_text.txt"
                        txt.write_text(text, encoding="utf-8")
                        self._ui(self._log, f"  + {txt.name}", "dim")
                        created += 1
                    if "JSON" in fmt:
                        js = Path(out_dir) / f"{base}_text.json"
                        js.write_text(json.dumps(
                            {"pdf": Path(pdf).name, "pages": info["pages"],
                             "chars": info["chars"], "text": text},
                            ensure_ascii=False, indent=2), encoding="utf-8")
                        self._ui(self._log, f"  + {js.name}", "dim")
                        created += 1
                    self._ui(self._set_progress, i / total)
                msg = i18n.t(self.lang, "extract_ok",
                             pages=pages_total, chars=chars_total)
                if ocr_used:
                    msg += " (OCR)"
                self._ui(self._finish_success, msg, out_dir, created)
            except Exception as exc:  # noqa: BLE001
                self._ui(self._fail, exc)

        threading.Thread(target=worker, daemon=True).start()

    # --------------------------------------------------------- merge
    def _run_merge(self):
        files = list(self.selected_files)
        if len(files) < 2:
            raise ValueError(i18n.t(self.lang, "err_merge"))
        output = filedialog.asksaveasfilename(
            title="PDF Toolkit",
            defaultextension=".pdf",
            initialfile="merged.pdf",
            filetypes=[("PDF file", "*.pdf")],
        )
        if not output:
            return

        self._start_busy()
        self._set_progress(0.4)
        self._log(f"Merging {len(files)} PDF(s) -> {Path(output).name}")

        def worker():
            try:
                pages = pdf_ops.merge_pdfs(files, output)
                msg = i18n.t(self.lang, "merge_ok", n=len(files), pages=pages)
                self._ui(self._finish_success, msg,
                         str(Path(output).parent), 1)
            except Exception as exc:  # noqa: BLE001
                self._ui(self._fail, exc)

        threading.Thread(target=worker, daemon=True).start()

    # --------------------------------------------------------- split
    def _run_split(self):
        files = list(self.selected_files)
        if not files:
            raise ValueError(i18n.t(self.lang, "err_no_pdf"))
        if len(files) > 1:
            raise ValueError("Split works on one PDF at a time.")
        choice = self.split_mode_menu.get()
        mode = ("all" if choice == i18n.t(self.lang, "split_all")
                else "range" if choice == i18n.t(self.lang, "split_range")
                else "chunk")
        value = self.split_value_entry.get().strip()
        if mode == "range":
            pdf_ops.parse_page_range(value or "",
                                     pdf_ops.count_pages(files[0]))
        elif mode == "chunk":
            try:
                n = int(value)
                assert n >= 1
            except Exception:  # noqa: BLE001
                raise ValueError(i18n.t(self.lang, "err_bad_n")) from None
        out_dir = self.output_var.get().strip() or pdf_ops.default_output_dir(
            files, "_split")

        self._start_busy()
        self._log(
            f"Splitting {Path(files[0]).name} ({mode} {value or ''})")

        def worker():
            try:
                created = pdf_ops.split_pdf(files[0], out_dir, mode, value)
                msg = i18n.t(self.lang, "split_ok", n=len(created))
                self._ui(self._finish_success, msg, out_dir, len(created))
            except Exception as exc:  # noqa: BLE001
                self._ui(self._fail, exc)

        threading.Thread(target=worker, daemon=True).start()

    # --------------------------------------------------------- clean
    def _run_clean(self):
        files = list(self.selected_files)
        if not files or not files[0].lower().endswith(".txt"):
            raise ValueError(i18n.t(self.lang, "err_no_txt"))
        src = files[0]
        out_dir = self.output_var.get().strip() or pdf_ops.default_output_dir(
            files, "_clean")
        formats = ["txt"]
        if self.pdf_check.get():
            formats.append("pdf")
        if self.docx_check.get():
            formats.append("docx")

        self._start_busy()
        self._set_progress(0.5)
        self._log(f"Cleaning {Path(src).name} -> {', '.join(formats)}")

        def worker():
            try:
                cleaner = TextCleanerExporter()
                txt_path = cleaner.process(src, out_dir, formats)
                chars = len(Path(txt_path).read_text(encoding="utf-8"))
                msg = i18n.t(self.lang, "clean_ok", chars=chars)
                self._ui(self._finish_success, msg, out_dir, len(formats))
            except Exception as exc:  # noqa: BLE001
                self._ui(self._fail, exc)

        threading.Thread(target=worker, daemon=True).start()

    # ---------------------------------------------------------- meta
    def _run_meta(self):
        files = list(self.selected_files)
        if not files:
            raise ValueError(i18n.t(self.lang, "err_no_pdf"))
        out_dir = self.output_var.get().strip() or pdf_ops.default_output_dir(
            files, "_nometa")
        total = len(files)

        self._start_busy()
        self._log(f"Removing metadata from {total} PDF(s)")

        def worker():
            try:
                all_fields = set()
                for i, pdf in enumerate(files, start=1):
                    self._ui(self._set_status,
                             i18n.t(self.lang, "progress_step", i=i, n=total))
                    out = (Path(out_dir)
                           / f"{Path(pdf).stem}_no_metadata.pdf")
                    removed = pdf_ops.remove_metadata(pdf, str(out))
                    all_fields.update(removed.keys())
                    if removed:
                        self._ui(self._log,
                                 f"  {Path(pdf).name}: "
                                 f"{len(removed)} field(s)", "dim")
                    else:
                        self._ui(self._log,
                                 i18n.t(self.lang, "meta_none",
                                        file=Path(pdf).name), "dim")
                    self._ui(self._set_progress, i / total)
                msg = i18n.t(self.lang, "meta_ok", n=total)
                details = ""
                if all_fields:
                    details = i18n.t(
                        self.lang, "meta_fields",
                        fields=", ".join(sorted(all_fields)))
                self._ui(self._finish_success, msg, out_dir, total, details)
            except Exception as exc:  # noqa: BLE001
                self._ui(self._fail, exc)

        threading.Thread(target=worker, daemon=True).start()

    # --------------------------------------------------------- reset
    def _reset_page(self):
        self.selected_files = []
        self._busy = False
        self._set_progress(0)
        self._set_status("")
        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        self._log(i18n.t(self.lang, "log_ready"), "dim")
        self.output_var.set("")
        self.open_folder_button.configure(state="disabled")
        if self.current_tool == "merge":
            self._refresh_merge_rows()
        else:
            self._refresh_files_summary()
        self.run_button.configure(state="normal",
                                  text=i18n.t(self.lang, "run"))
