"""
core/evaluator.py
─────────────────
Preprocess and numerically evaluate mathematical expressions.

Usage (standalone):
    from core.evaluator import evaluate, preprocess
    print(evaluate("2*pi + sqrt(9)"))   # → 9.283...
    print(evaluate("sin(30)", deg=True)) # → 0.5
"""

import re
import math
from .namespace import SAFE_NS


# ── Preprocessing ─────────────────────────────────────────────────────────────

def preprocess(expr: str) -> str:
    """
    Normalise a user-typed expression so Python's eval can handle it.

    Transformations applied:
    - Unicode symbols → ASCII  (π→pi, ×→*, ÷→/, ^→**, √→sqrt, ∞→inf)
    - Implicit multiplication  (2pi → 2*pi, 2sin → 2*sin, 3(… → 3*(…)
    """
    expr = expr.strip()
    # unicode aliases
    expr = (expr
            .replace("π",  "pi")
            .replace("×",  "*")
            .replace("÷",  "/")
            .replace("^",  "**")
            .replace("√",  "sqrt")
            .replace("∞",  "inf")
            .replace("²",  "**2")
            .replace("³",  "**3"))
    # implicit multiplication
    expr = re.sub(r'(\d)(pi|e\b|tau|inf)',                   r'\1*\2',  expr)
    expr = re.sub(r'(\d)(sin|cos|tan|log|exp|sqrt|abs|factorial)', r'\1*\2', expr)
    expr = re.sub(r'(\d)\(',  r'\1*(', expr)
    expr = re.sub(r'\)(\d)',  r')*\1', expr)
    return expr


# ── Angle-mode wrapper ─────────────────────────────────────────────────────────

def _deg_wrap(expr: str) -> str:
    """Wrap trig functions so they accept degrees instead of radians."""
    return re.sub(r'\b(sin|cos|tan)\(', lambda m: f"{m.group(1)}(math.radians(", expr)
    # Note: this is a simple wrap; complex nested calls may need parens balanced separately


def _inject_deg_close(expr: str) -> str:
    """Close the extra radians() paren inserted by _deg_wrap."""
    # For each wrapped trig call we need an extra closing paren before the outermost.
    # Simpler: replace in namespace instead of AST manipulation.
    return expr  # handled via namespace swap below


# ── Public API ────────────────────────────────────────────────────────────────

def evaluate(expr: str, *, deg: bool = False) -> float | complex:
    """
    Evaluate a mathematical expression string and return a numeric result.

    Parameters
    ----------
    expr : str
        The expression to evaluate (e.g. "sin(pi/6)", "sqrt(2)", "3^4").
    deg : bool
        If True, trig functions (sin/cos/tan) accept degrees.

    Returns
    -------
    float or complex

    Raises
    ------
    ValueError  if the expression cannot be evaluated.
    """
    processed = preprocess(expr)

    ns = dict(SAFE_NS)   # shallow copy so we can mutate safely

    if deg:
        ns["sin"] = lambda x: math.sin(math.radians(x))
        ns["cos"] = lambda x: math.cos(math.radians(x))
        ns["tan"] = lambda x: math.tan(math.radians(x))
        ns["asin"] = lambda x: math.degrees(math.asin(x))
        ns["acos"] = lambda x: math.degrees(math.acos(x))
        ns["atan"] = lambda x: math.degrees(math.atan(x))

    try:
        result = eval(processed, ns)  # noqa: S307
    except Exception as exc:
        raise ValueError(f"Cannot evaluate '{expr}': {exc}") from exc

    return result


def format_result(value: float | complex, precision: int = 10) -> str:
    """Return a clean string representation of a numeric result."""
    if isinstance(value, complex):
        if value.imag == 0:
            value = value.real
        else:
            return f"{value:.{precision}g}"
    if isinstance(value, float):
        if value == int(value) and abs(value) < 1e15:
            return str(int(value))
        return f"{value:.{precision}g}"
    return str(value)
