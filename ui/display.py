"""
ui/display.py
─────────────
The calculator display panel (sub-expression, main input, result).
"""

import tkinter as tk
from .theme import (
    SURFACE, BORDER, ACCENT, TEXT, TEXT_DIM,
    FONT_DISPLAY, FONT_SM_DISP,
)


class Display(tk.Frame):
    """
    Three-line display:
      • sub_text  – previous expression / memory indicator (dim)
      • main_text – current input expression (bright)
      • result    – computed result (accent colour)
    """

    MAX_CHARS = 22   # truncate beyond this many chars

    def __init__(self, parent: tk.Widget, **kwargs):
        super().__init__(parent, bg=SURFACE, **kwargs)
        self.configure(
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        self._build()

    def _build(self):
        self._sub_var  = tk.StringVar(value="")
        self._main_var = tk.StringVar(value="0")
        self._res_var  = tk.StringVar(value="")

        tk.Label(
            self, textvariable=self._sub_var,
            font=FONT_SM_DISP, bg=SURFACE, fg=TEXT_DIM,
            anchor="e", pady=4, padx=14,
        ).pack(fill="x")

        tk.Label(
            self, textvariable=self._main_var,
            font=FONT_DISPLAY, bg=SURFACE, fg=TEXT,
            anchor="e", padx=14, pady=8,
        ).pack(fill="x")

        tk.Label(
            self, textvariable=self._res_var,
            font=("Courier New", 15), bg=SURFACE, fg=ACCENT,
            anchor="e", padx=14, pady=6,
        ).pack(fill="x")

    # ── Public setters ────────────────────────────────────────────────────────

    def set_expression(self, expr: str):
        """Update the main (input) line."""
        txt = expr or "0"
        if len(txt) > self.MAX_CHARS:
            txt = "…" + txt[-(self.MAX_CHARS - 1):]
        self._main_var.set(txt)

    def set_result(self, result: str):
        """Update the result line."""
        self._res_var.set(result)

    def set_sub(self, sub: str):
        """Update the sub-expression / memory label."""
        self._sub_var.set(sub)

    def clear(self):
        self._sub_var.set("")
        self._main_var.set("0")
        self._res_var.set("")
