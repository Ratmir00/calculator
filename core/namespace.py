"""
core/namespace.py
─────────────────
Safe math namespace used by the evaluator.
Import SAFE_NS and inject your own symbols if needed.
"""

import math
import cmath
from fractions import Fraction

SAFE_NS: dict = {
    "__builtins__": {},
    # built-ins
    "abs": abs, "round": round, "min": min, "max": max,
    "pow": pow, "sum": sum, "int": int, "float": float, "complex": complex,
    # real math
    "sin":     math.sin,   "cos":     math.cos,   "tan":     math.tan,
    "asin":    math.asin,  "acos":    math.acos,  "atan":    math.atan,
    "atan2":   math.atan2,
    "sinh":    math.sinh,  "cosh":    math.cosh,  "tanh":    math.tanh,
    "asinh":   math.asinh, "acosh":   math.acosh, "atanh":   math.atanh,
    "log":     math.log,   "log2":    math.log2,  "log10":   math.log10,
    "exp":     math.exp,
    "sqrt":    math.sqrt,
    "cbrt":    lambda x: math.copysign(abs(x) ** (1 / 3), x),
    "ceil":    math.ceil,  "floor":   math.floor,
    "factorial": math.factorial,
    "gcd":     math.gcd,
    "degrees": math.degrees, "radians": math.radians,
    "hypot":   math.hypot,
    "comb":    math.comb,  "perm":    math.perm,
    "nCr":     math.comb,  "nPr":     math.perm,
    "isfinite": math.isfinite, "isinf": math.isinf, "isnan": math.isnan,
    # complex math
    "csin":    cmath.sin,  "ccos":    cmath.cos,  "ctan":    cmath.tan,
    "clog":    cmath.log,  "csqrt":   cmath.sqrt, "cexp":    cmath.exp,
    "j":       1j,
    # constants
    "pi":  math.pi, "e":   math.e, "tau": math.tau, "inf": math.inf,
    # extras
    "Fraction":  Fraction,
    "log_":      lambda x, b: math.log(x, b),   # log_(value, base)
}
