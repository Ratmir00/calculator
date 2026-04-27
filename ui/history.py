"""
ui/history.py
─────────────
Scrollable history panel.
Double-click an entry to recall the original expression.
"""

import tkinter as tk
from .theme import (
    SURFACE, BORDER, TEXT_DIM, ACCENT2, BG,
    ERROR, FONT_LABEL, FONT_HIST,
)


class HistoryPanel(tk.Frame):
    """
    Sidebar showing a scrollable list of past calculations.

    Parameters
    ----------
    parent      : tk.Widget
    on_recall   : callable(expression: str)
                  Called with the original expression when user double-clicks.
    """

    _MAX_LABEL = 34   # max chars shown per entry in the listbox

    def __init__(self, parent: tk.Widget, on_recall=None, **kwargs):
        super().__init__(parent, bg=SURFACE, **kwargs)
        self._on_recall  = on_recall
        self._entries: list[str] = []   # full "expr = result" strings
        self._exprs:   list[str] = []   # just the expression part
        self._build()

    def _build(self):
        tk.Label(self, text="HISTORY", font=FONT_LABEL,
                 bg=SURFACE, fg=TEXT_DIM, pady=8).pack()

        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        scroll = tk.Scrollbar(self)
        scroll.pack(side="right", fill="y")

        self._listbox = tk.Listbox(
            self, font=FONT_HIST,
            bg=SURFACE, fg=TEXT_DIM,
            selectbackground=ACCENT2, selectforeground=BG,
            relief="flat", bd=0,
            yscrollcommand=scroll.set,
        )
        self._listbox.pack(fill="both", expand=True)
        scroll.configure(command=self._listbox.yview)
        self._listbox.bind("<Double-Button-1>", self._on_double_click)

        tk.Button(
            self, text="Clear History", font=FONT_LABEL,
            bg=SURFACE, fg=ERROR, relief="flat", cursor="hand2",
            command=self.clear,
        ).pack(pady=4)

    # ── Public API ────────────────────────────────────────────────────────────

    def add(self, expression: str, result: str):
        """Prepend a new entry."""
        full  = f"{expression} = {result}"
        label = full[:self._MAX_LABEL] + ("…" if len(full) > self._MAX_LABEL else "")
        self._entries.insert(0, full)
        self._exprs.insert(0, expression)
        self._listbox.insert(0, label)

    def clear(self):
        self._entries.clear()
        self._exprs.clear()
        self._listbox.delete(0, tk.END)

    # ── Internal ──────────────────────────────────────────────────────────────

    def _on_double_click(self, _event):
        sel = self._listbox.curselection()
        if sel and self._on_recall:
            self._on_recall(self._exprs[sel[0]])
