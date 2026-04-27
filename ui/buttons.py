"""
ui/buttons.py
─────────────
Button grid layout definition and the ButtonGrid widget.

Each entry is (label, type, col_span).
Types map to colours via ui.theme.BUTTON_COLORS.
"""

import tkinter as tk
from .theme import BUTTON_COLORS, BORDER, FONT_BTN


# ── Layout table ─────────────────────────────────────────────────────────────
#   (label,  type,   col_span)
LAYOUT: list[list[tuple[str, str, int]]] = [
    # row 0 – memory
    [("MC","mem",1), ("MR","mem",1), ("M+","mem",1), ("M-","mem",1), ("MS","mem",1)],
    # row 1-2 – trig / hyp / log
    [("sin","fn",1), ("cos","fn",1), ("tan","fn",1), ("log","fn",1), ("ln","fn",1)],
    [("asin","fn",1),("acos","fn",1),("atan","fn",1),("√","fn",1),   ("x²","fn",1)],
    # row 3 – extras
    [("x!","fn",1), ("nCr","fn",1), ("nPr","fn",1), ("π","sym",1), ("e","sym",1)],
    # row 4 – clear / parens / ops
    [("AC","clr",1), ("(","paren",1), (")","paren",1), ("%","op",1), ("÷","op",1)],
    # rows 5-7 – digit pad
    [("7","dig",1), ("8","dig",1), ("9","dig",1), ("×","op",1), ("DEL","clr",1)],
    [("4","dig",1), ("5","dig",1), ("6","dig",1), ("-","op",1),  ("^","op",1)],
    [("1","dig",1), ("2","dig",1), ("3","dig",1), ("+","op",1),  ("=","eq",2)],
    # row 8 – 0 / dot / negate / exp
    [("0","dig",2), (".","dig",1), ("(-)","fn",1), ("EXP","fn",1)],
]


class ButtonGrid(tk.Frame):
    """
    Renders the calculator button grid.

    Parameters
    ----------
    parent     : tk.Widget
    on_press   : callable(label: str)  – called when any button is clicked
    bg         : background colour (default from theme)
    """

    def __init__(self, parent: tk.Widget, on_press, bg: str = "#0d0f14", **kwargs):
        super().__init__(parent, bg=bg, **kwargs)
        self._on_press = on_press
        self._bg       = bg
        self._build()

    def _build(self):
        for row in LAYOUT:
            rf = tk.Frame(self, bg=self._bg)
            rf.pack(fill="x", pady=2)
            for label, typ, span in row:
                bg, fg = BUTTON_COLORS.get(typ, ("#1e2333", "#e8eaf6"))
                btn = tk.Button(
                    rf, text=label, font=FONT_BTN,
                    bg=bg, fg=fg,
                    activebackground=BORDER, activeforeground=fg,
                    relief="flat", bd=0,
                    pady=12, padx=0, cursor="hand2",
                    command=lambda l=label: self._on_press(l),
                )
                btn.pack(side="left", fill="x", expand=True, padx=2)
                # hover
                _bg = bg  # capture
                btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=BORDER))
                btn.bind("<Leave>", lambda e, b=btn, c=_bg: b.configure(bg=c))
