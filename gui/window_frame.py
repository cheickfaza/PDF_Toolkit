"""WindowMixin: main window shell (sidebar, top bar, footer, language)."""

import platform

import customtkinter as ctk

import i18n
from app_common import (
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_BG,
    COLOR_BORDER,
    COLOR_CARD,
    COLOR_CARD_HOVER,
    COLOR_MUTED,
    COLOR_SIDEBAR,
    COLOR_TEXT,
    Image,
    PIL_OK,
    REPO_URL,
    asset,
)


class WindowMixin:
    """Builds the window shell: icon, fonts, sidebar, top bar and footer."""

    def _set_window_icon(self):
        ico = asset("icon.ico")
        png = asset("icon.png")
        try:
            if platform.system() == "Windows" and ico.exists():
                self.iconbitmap(str(ico))
                return
            if PIL_OK and png.exists():
                image = Image.open(png)
                self._icon_ref = ImageTk.PhotoImage(image)
                self.iconphoto(True, self._icon_ref)
                return
            if ico.exists():
                self.iconbitmap(str(ico))
        except Exception:
            pass

    def _init_fonts(self):
        system = platform.system()
        if system == "Windows":
            self._family, self._mono_family = "Segoe UI", "Consolas"
        elif system == "Darwin":
            self._family, self._mono_family = "Helvetica", "Menlo"
        else:
            self._family, self._mono_family = "DejaVu Sans", "DejaVu Sans Mono"
        f = self._family
        self.font_title = ctk.CTkFont(family=f, size=24, weight="bold")
        self.font_subtitle = ctk.CTkFont(family=f, size=13)
        self.font_section = ctk.CTkFont(family=f, size=15, weight="bold")
        self.font_body = ctk.CTkFont(family=f, size=13)
        self.font_small = ctk.CTkFont(family=f, size=11)
        self.font_mono = ctk.CTkFont(family=self._mono_family, size=12)

    def _build_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self._build_sidebar()
        self._build_main()

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=230, corner_radius=0,
                               fg_color=COLOR_SIDEBAR)
        sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        sidebar.grid_propagate(False)

        # Logo block
        logo_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        logo_frame.pack(fill="x", padx=20, pady=(24, 20))

        png = asset("icon.png")
        if PIL_OK and png.exists():
            try:
                ctk_image = ctk.CTkImage(light_image=Image.open(png),
                                         size=(40, 40))
                ctk.CTkLabel(logo_frame, image=ctk_image, text="").pack(
                    side="left", padx=(0, 12))
            except Exception:
                pass

        text_frame = ctk.CTkFrame(logo_frame, fg_color="transparent")
        text_frame.pack(side="left")
        ctk.CTkLabel(
            text_frame,
            text=i18n.t(self.lang, "app_name"),
            font=ctk.CTkFont(family=self._family, size=19, weight="bold"),
            text_color=COLOR_TEXT,
            anchor="w",
        ).pack(anchor="w")
        ctk.CTkLabel(
            text_frame,
            text=i18n.t(self.lang, "tagline"),
            font=self.font_small,
            text_color=COLOR_MUTED,
            anchor="w",
        ).pack(anchor="w")

        # Navigation
        self._nav_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        self._nav_frame.pack(fill="x", padx=12, pady=(0, 10))
        self._build_nav_buttons()

        # Bottom of the sidebar
        bottom = ctk.CTkFrame(sidebar, fg_color="transparent")
        bottom.pack(side="bottom", fill="x", padx=20, pady=16)
        ctk.CTkLabel(
            bottom,
            text=f"v{self.version} - MIT License",
            font=self.font_small,
            text_color=COLOR_MUTED,
        ).pack(anchor="w")
        ctk.CTkLabel(
            bottom,
            text=i18n.t(self.lang, "footer_offline"),
            font=self.font_small,
            text_color=COLOR_MUTED,
            wraplength=180,
            justify="left",
        ).pack(anchor="w", pady=(6, 0))

    def _build_nav_buttons(self):
        from app_common import TOOL_ORDER

        for widget in self._nav_frame.winfo_children():
            widget.destroy()
        self._nav_buttons.clear()
        for key in TOOL_ORDER + ["about"]:
            active = key == self.current_tool
            btn = ctk.CTkButton(
                self._nav_frame,
                text=i18n.t(self.lang, f"nav_{key}"),
                anchor="w",
                height=42,
                corner_radius=10,
                font=ctk.CTkFont(family=self._family, size=13,
                                 weight="bold" if active else "normal"),
                fg_color=COLOR_CARD_HOVER if active else "transparent",
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_TEXT if active else COLOR_MUTED,
                command=lambda k=key: self.show_tool(k),
            )
            btn.pack(fill="x", pady=2)
            self._nav_buttons[key] = btn

    def _build_main(self):
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.grid(row=0, column=1, sticky="nsew", padx=28, pady=(24, 0))
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(1, weight=1)

        # Top bar: page title + language switch
        topbar = ctk.CTkFrame(main, fg_color="transparent")
        topbar.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        topbar.grid_columnconfigure(0, weight=1)

        right = ctk.CTkFrame(topbar, fg_color="transparent")
        right.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(right, text="FR / EN", font=self.font_small,
                     text_color=COLOR_MUTED).pack(side="left", padx=(0, 8))
        self.lang_seg = ctk.CTkSegmentedButton(
            right,
            values=["FR", "EN"],
            command=self._on_language_change,
            font=self.font_small,
            selected_color=COLOR_ACCENT,
            selected_hover_color=COLOR_ACCENT_HOVER,
            fg_color=COLOR_CARD,
            unselected_color=COLOR_CARD,
            unselected_hover_color=COLOR_CARD_HOVER,
            text_color=COLOR_TEXT,
        )
        self.lang_seg.set("FR")
        self.lang_seg.pack(side="left")

        self.content = ctk.CTkFrame(main, fg_color="transparent")
        self.content.grid(row=1, column=0, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        # Footer
        footer = ctk.CTkFrame(self, height=42, corner_radius=0,
                              fg_color=COLOR_SIDEBAR)
        footer.grid(row=1, column=1, sticky="ew")
        footer.grid_propagate(False)
        footer.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            footer,
            text=i18n.t(self.lang, "footer_offline"),
            font=self.font_small,
            text_color=COLOR_MUTED,
            anchor="w",
        ).grid(row=0, column=0, padx=24, sticky="w")
        ctk.CTkButton(
            footer,
            text=i18n.t(self.lang, "footer_repo"),
            width=140,
            height=28,
            font=self.font_small,
            fg_color="transparent",
            border_width=1,
            border_color=COLOR_BORDER,
            hover_color=COLOR_CARD_HOVER,
            text_color=COLOR_TEXT,
            command=lambda: webbrowser_open(REPO_URL),
        ).grid(row=0, column=1, padx=20, sticky="e")

    def _on_language_change(self, value: str):
        self.lang = value.lower()
        for key, btn in self._nav_buttons.items():
            btn.configure(text=i18n.t(self.lang, f"nav_{key}"))
        self.show_tool(self.current_tool)


def webbrowser_open(url: str):
    import webbrowser

    webbrowser.open(url)
