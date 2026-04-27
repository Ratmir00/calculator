"""
ui/app.py
─────────
Main application window — wires Display, ButtonGrid, HistoryPanel,
and the core solver together.
"""

import re
import tkinter as tk

from core         import solve_problem, Memory, SYMPY_AVAILABLE
from .display     import Display
from .buttons     import ButtonGrid
from .history     import HistoryPanel
from .theme       import (
    BG, SURFACE, SURFACE2, BORDER,
    ACCENT, ACCENT2, SUCCESS, WARNING, ERROR,
    TEXT, TEXT_DIM, TEXT_MUT,
    FONT_MONO, FONT_BTN_SM, FONT_LABEL,
)


class App(tk.Tk):
    """Scientific Calculator main window."""

    def __init__(self):
        super().__init__()
        self.title("Scientific Calculator")
        self.configure(bg=BG)
        self.minsize(560, 760)
        self.resizable(True, True)

        self._expr   = ""
        self._ans    = ""
        self._memory = Memory()
        self._deg    = False   # False = RAD

        self._build_ui()
        self._bind_keys()

    # ── UI construction ───────────────────────────────────────────────────────

    def _build_ui(self):
        self._build_header()

        main = tk.Frame(self, bg=BG)
        main.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # Display
        self._display = Display(main)
        self._display.pack(fill="x", pady=(12, 8))

        # Equation solve bar
        self._build_eq_bar(main)

        # Hint text
        hint = ("  diff(sin(x))  |  int(x^2,0,1)  |  x^2+3x=10  |  "
                "simplify((x^2-1)/(x-1))  |  lim(sin(x)/x,x,0)")
        tk.Label(main, text=hint, font=FONT_LABEL,
                 bg=BG, fg=TEXT_MUT, anchor="w").pack(fill="x", padx=2)

        # Button grid + history side-by-side
        mid = tk.Frame(main, bg=BG)
        mid.pack(fill="both", expand=True, pady=(8, 0))

        self._btn_grid = ButtonGrid(mid, on_press=self._btn_press, bg=BG)
        self._btn_grid.pack(side="left", fill="both", expand=True)

        self._history = HistoryPanel(mid, on_recall=self._recall_expr, width=170)
        self._history.pack(side="right", fill="y", padx=(8, 0))
        self._history.pack_propagate(False)

    def _build_header(self):
        hdr = tk.Frame(self, bg=SURFACE, pady=8)
        hdr.pack(fill="x")

        tk.Label(hdr, text="Scientific Calculator", font=("Courier New", 16, "bold"),
                 bg=SURFACE, fg=ACCENT).pack(side="left", padx=18)

        # SymPy status
        sym_col  = SUCCESS if SYMPY_AVAILABLE else WARNING
        sym_text = "SymPy ✓" if SYMPY_AVAILABLE else "SymPy ✗  (pip install sympy)"
        tk.Label(hdr, text=sym_text, font=FONT_LABEL,
                 bg=SURFACE, fg=sym_col).pack(side="left", padx=10)

        # RAD / DEG toggle
        self._rad_var = tk.StringVar(value="RAD")
        tk.Label(hdr, text="MODE:", font=FONT_LABEL,
                 bg=SURFACE, fg=TEXT_DIM).pack(side="right", padx=4)
        for val in ("RAD", "DEG"):
            tk.Radiobutton(
                hdr, text=val, variable=self._rad_var, value=val,
                indicatoron=False, font=FONT_LABEL,
                bg=SURFACE2, fg=TEXT_DIM,
                selectcolor=ACCENT, activebackground=SURFACE,
                relief="flat", padx=6, pady=3,
                command=self._on_mode_toggle,
            ).pack(side="right", padx=4)

    def _build_eq_bar(self, parent):
        bar = tk.Frame(parent, bg=SURFACE2)
        bar.pack(fill="x", pady=(0, 8))
        bar.configure(highlightbackground=BORDER, highlightthickness=1)

        tk.Label(bar, text="SOLVE:", font=FONT_LABEL,
                 bg=SURFACE2, fg=TEXT_DIM, padx=8).pack(side="left")

        self._eq_entry = tk.Entry(
            bar, font=FONT_MONO, bg=SURFACE2, fg=ACCENT2,
            insertbackground=ACCENT2, relief="flat", bd=4,
        )
        self._eq_entry.pack(side="left", fill="x", expand=True)
        self._eq_entry.bind("<Return>", lambda _: self._solve_from_bar())

        tk.Button(
            bar, text="SOLVE", font=FONT_BTN_SM,
            bg=ACCENT2, fg=BG, relief="flat", padx=10, pady=5,
            activebackground=ACCENT, cursor="hand2",
            command=self._solve_from_bar,
        ).pack(side="right", padx=4, pady=4)

    # ── Key bindings ──────────────────────────────────────────────────────────

    def _bind_keys(self):
        self.bind("<Key>",       self._key_press)
        self.bind("<Return>",    lambda _: self._btn_press("="))
        self.bind("<BackSpace>", lambda _: self._btn_press("DEL"))
        self.bind("<Escape>",    lambda _: self._btn_press("AC"))

    def _key_press(self, event):
        ch = event.char
        if ch in "0123456789.+-*/()%^":
            self._append(ch.replace("*", "×").replace("/", "÷"))

    # ── Button handler ────────────────────────────────────────────────────────

    def _btn_press(self, label: str):
        match label:
            case "AC":
                self._expr = ""
                self._display.clear()
            case "DEL":
                self._expr = self._expr[:-1]
            case "=":
                self._evaluate()
                return
            case "(-)" :
                self._append("-")
            case "EXP" :
                self._append("e")
            case "π"   :
                self._append("π")
            case "e"   :
                self._append("e")
            case "x²"  :
                self._append("^2")
            case "√"   :
                self._append("sqrt(")
            case "x!"  :
                self._append("factorial(")
            case "nCr" :
                self._append("nCr(")
            case "nPr" :
                self._append("nPr(")
            case "sin" | "cos" | "tan" | "asin" | "acos" | "atan":
                self._append(f"{label}(")
            case "log" :
                self._append("log10(")
            case "ln"  :
                self._append("log(")
            # memory
            case "MC"  :
                self._memory.clear()
                self._display.set_sub("M = 0")
            case "MR"  :
                self._append(str(self._memory.recall()))
            case "M+"  :
                self._memory_op(self._memory.add)
            case "M-"  :
                self._memory_op(self._memory.subtract)
            case "MS"  :
                self._memory_op(self._memory.store)
            case _:
                self._append(label)

        self._display.set_expression(self._expr)

    def _memory_op(self, fn):
        try:
            from core.evaluator import evaluate
            val = evaluate(self._expr or "0", deg=self._deg)
            fn(float(val))
            self._display.set_sub(f"M = {self._memory}")
        except Exception:
            pass

    # ── Evaluation ────────────────────────────────────────────────────────────

    def _evaluate(self):
        if not self._expr:
            return
        expr   = self._expr
        result = solve_problem(expr, deg=self._deg)
        self._display.set_sub(expr)
        self._display.set_result(result)
        self._history.add(expr, result)

        # Try to use the result as the next starting value
        first_val = result.split("\n")[0].split("=")[-1].strip()
        try:
            float(first_val)
            self._ans  = first_val
            self._expr = first_val
        except ValueError:
            self._ans  = ""
            self._expr = ""

        self._display.set_expression(self._expr)

    def _solve_from_bar(self):
        prob = self._eq_entry.get().strip()
        if not prob:
            return
        result = solve_problem(prob, deg=self._deg)
        self._display.set_sub(prob)
        self._display.set_result(result)
        self._history.add(prob, result)

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _append(self, ch: str):
        if not self._expr and ch in ("×", "÷", "+", "^", "%"):
            if self._ans:
                self._expr = self._ans
            else:
                return
        self._expr += ch

    def _recall_expr(self, expr: str):
        self._expr = expr
        self._display.set_expression(self._expr)

    def _on_mode_toggle(self):
        self._deg = (self._rad_var.get() == "DEG")
