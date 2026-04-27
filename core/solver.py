"""
core/solver.py
──────────────
High-level equation / expression solver.

Works in two modes
──────────────────
• **SymPy mode** (default when sympy is installed):
    Handles algebraic equations, calculus, simplification, factoring, etc.
• **Numeric fallback**:
    Falls back to core.evaluator when sympy is unavailable.

Standalone usage
────────────────
    from core.solver import solve_problem

    print(solve_problem("x^2 - 5x + 6 = 0"))
    # x = 2
    # x = 3

    print(solve_problem("diff(sin(x^2))"))
    # d/dx = 2*x*cos(x**2)

    print(solve_problem("int(x^2, 0, 3)"))
    # ∫ = 9.0

    print(solve_problem("2 + 2"))
    # 4
"""

import re
from .evaluator import evaluate, format_result

# ── SymPy availability ────────────────────────────────────────────────────────
try:
    import sympy as sp
    from sympy import (
        symbols, solve, simplify, expand, factor,
        diff, integrate, series, limit,
        sin, cos, tan, asin, acos, atan,
        sinh, cosh, tanh,
        log, exp, sqrt, pi, E, I, oo,
        Rational, Matrix,
    )
    from sympy.parsing.sympy_parser import (
        parse_expr,
        standard_transformations,
        implicit_multiplication_application,
    )
    SYMPY_AVAILABLE = True
except ImportError:
    SYMPY_AVAILABLE = False


# ── SymPy helpers ─────────────────────────────────────────────────────────────

_TRANSFORMS = None  # lazy-initialised


def _transforms():
    global _TRANSFORMS
    if _TRANSFORMS is None:
        _TRANSFORMS = standard_transformations + (implicit_multiplication_application,)
    return _TRANSFORMS


def _local_symbols() -> dict:
    """Common single-letter symbols."""
    return {ch: symbols(ch) for ch in "xyzntabcm"}


def _parse(expr_str: str, local: dict | None = None) -> "sp.Expr":
    lc = _local_symbols()
    if local:
        lc.update(local)
    return parse_expr(expr_str, local_dict=lc, transformations=_transforms())


def _fmt_sympy(value) -> str:
    """Convert a SymPy result to a clean string."""
    try:
        f = float(value)
        return format_result(f)
    except (TypeError, ValueError):
        pass
    try:
        c = complex(value)
        return format_result(c)
    except (TypeError, ValueError):
        pass
    return str(value)


# ── Dispatch patterns ─────────────────────────────────────────────────────────

def _try_derivative(prob: str) -> str | None:
    """Match diff(expr) or d/dx(expr)."""
    m = re.match(r"(?:d/d([a-z])|diff)\s*\((.+)\)$", prob, re.I)
    if not m:
        return None
    var_name = m.group(1) or "x"
    var = symbols(var_name)
    expr = _parse(m.group(2))
    result = diff(expr, var)
    return f"d/d{var_name} = {result}"


def _try_definite_integral(prob: str) -> str | None:
    """Match int(expr, a, b) or integral(expr, a, b)."""
    m = re.match(
        r"(?:int|integral)\s*\((.+),\s*(-?[\d.eE+\-]+),\s*(-?[\d.eE+\-]+)\)$",
        prob, re.I
    )
    if not m:
        return None
    expr = _parse(m.group(1))
    a, b = float(m.group(2)), float(m.group(3))
    result = integrate(expr, (symbols("x"), a, b))
    return f"∫ = {_fmt_sympy(result)}"


def _try_indefinite_integral(prob: str) -> str | None:
    """Match int(expr) or integral(expr)."""
    m = re.match(r"(?:int|integral)\s*\((.+)\)$", prob, re.I)
    if not m:
        return None
    expr = _parse(m.group(1))
    result = integrate(expr, symbols("x"))
    return f"∫ dx = {result} + C"


def _try_limit(prob: str) -> str | None:
    """Match lim(expr, var, point)."""
    m = re.match(r"lim\s*\((.+),\s*([a-z]),\s*(.+)\)$", prob, re.I)
    if not m:
        return None
    expr = _parse(m.group(1))
    var  = symbols(m.group(2).strip())
    pt   = _parse(m.group(3).strip())
    result = limit(expr, var, pt)
    return f"lim = {_fmt_sympy(result)}"


def _try_transform(prob: str) -> str | None:
    """Match simplify(…), expand(…), factor(…)."""
    for cmd, fn in (("simplify", simplify), ("expand", expand), ("factor", factor)):
        m = re.match(rf"{cmd}\s*\((.+)\)$", prob, re.I)
        if m:
            expr = _parse(m.group(1))
            result = fn(expr)
            return f"{cmd} = {result}"
    return None


def _try_equation(prob: str) -> str | None:
    """Solve lhs = rhs for free variables."""
    if "=" not in prob:
        return None
    lhs_s, rhs_s = prob.split("=", 1)
    lhs = _parse(lhs_s)
    rhs = _parse(rhs_s)
    eqn = lhs - rhs

    free = eqn.free_symbols
    if not free:
        return "True" if sp.simplify(eqn) == 0 else "False (no solution)"

    var = sorted(free, key=str)[0]
    sols = solve(eqn, var)

    if not sols:
        return "No solution"

    parts = []
    for s in sols:
        parts.append(f"{var} = {_fmt_sympy(s)}")
    return "\n".join(parts)


def _try_bare_sympy(prob: str) -> str | None:
    """Try to parse and simplify a bare expression."""
    try:
        expr   = _parse(prob)
        simple = simplify(expr)
        return _fmt_sympy(simple)
    except Exception:
        return None


# ── Public API ────────────────────────────────────────────────────────────────

def solve_problem(problem: str, *, deg: bool = False) -> str:
    """
    Solve or evaluate *problem* and return a result string.

    Parameters
    ----------
    problem : str
        Anything from a plain numeric expression ("2^10") to a full
        algebraic equation ("x^3 - 6x^2 + 11x = 6") or a calculus
        command ("diff(cos(x^2))").
    deg : bool
        Pass True to interpret trig arguments as degrees (numeric path).

    Returns
    -------
    str — human-readable result, possibly multi-line for multi-root equations.

    Supported syntax
    ────────────────
    Numeric:
        2 + 2,  sin(pi/4),  factorial(10),  nCr(10, 3)

    Symbolic (requires sympy):
        Equations:   x^2 - 5x + 6 = 0
        Derivative:  diff(sin(x^2))   or  d/dx(sin(x^2))
        Integral:    int(x^2)         or  int(x^2, 0, 1)
        Limit:       lim(sin(x)/x, x, 0)
        Algebra:     simplify((x^2-1)/(x-1))
                     expand((x+1)^3)
                     factor(x^2-5x+6)
    """
    problem = (problem
               .strip()
               .replace("π", "pi")
               .replace("×", "*")
               .replace("÷", "/")
               .replace("^", "**"))

    # ── 1. Pure numeric (no '=' and no alpha tokens that look symbolic) ───────
    if "=" not in problem:
        try:
            val = evaluate(problem, deg=deg)
            return format_result(val)
        except ValueError:
            pass   # fall through to SymPy

    # ── 2. SymPy path ─────────────────────────────────────────────────────────
    if SYMPY_AVAILABLE:
        for handler in (
            _try_derivative,
            _try_definite_integral,
            _try_indefinite_integral,
            _try_limit,
            _try_transform,
            _try_equation,
            _try_bare_sympy,
        ):
            result = handler(problem)
            if result is not None:
                return result

    # ── 3. Numeric fallback ───────────────────────────────────────────────────
    if "=" in problem:
        return "Install sympy for equation solving:  pip install sympy"
    try:
        val = evaluate(problem, deg=deg)
        return format_result(val)
    except ValueError as exc:
        return f"Error: {exc}"
