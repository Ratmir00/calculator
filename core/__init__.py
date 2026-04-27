"""
calculator.core
───────────────
Public API for the math engine.  Import from here in your own projects:

    from .core import solve_problem, evaluate, Memory

Or, if you copied only the core/ folder:

    from core import solve_problem, evaluate, Memory
"""

from .evaluator import evaluate, format_result, preprocess
from .solver    import solve_problem, SYMPY_AVAILABLE
from .memory    import Memory

__all__ = [
    "evaluate",
    "format_result",
    "preprocess",
    "solve_problem",
    "Memory",
    "SYMPY_AVAILABLE",
]
