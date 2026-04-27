"""
scientific_calc
──────────
Scientific Calculator — importable math engine + optional Tkinter UI.

Quick start
───────────
Run the full desktop app:
    python main.py

Use only the math engine in your own script:
    from core import solve_problem, evaluate, Memory

    print(solve_problem("x^2 - 4 = 0"))      # x = -2 / x = 2
    print(solve_problem("diff(sin(x^2))"))    # d/dx = 2*x*cos(x**2)
    print(evaluate("sin(pi/6)"))              # 0.5
"""

from .core import solve_problem, evaluate, format_result, Memory, SYMPY_AVAILABLE

__all__ = [
    "solve_problem",
    "evaluate",
    "format_result",
    "Memory",
    "SYMPY_AVAILABLE",
]
