# Scientific Calculator

A modular Python desktop calculator.  
**The math engine (`core/`) works completely independently of the GUI.**

---

## File Structure

```
calculator/
├── main.py              ← run the desktop app
├── core/
│   ├── __init__.py      ← public API: solve_problem, evaluate, Memory
│   ├── namespace.py     ← safe math builtins for eval
│   ├── evaluator.py     ← numeric expression evaluator
│   ├── solver.py        ← equation / calculus solver (uses SymPy)
│   └── memory.py        ← calculator memory (MC/MR/M+/M−/MS)
└── ui/
    ├── __init__.py
    ├── app.py           ← main Tk window
    ├── display.py       ← display panel widget
    ├── buttons.py       ← button grid widget + layout table
    ├── history.py       ← history sidebar widget
    └── theme.py         ← colours, fonts, button colour map
```

---

## Run the desktop app

```bash
pip install sympy        # optional but unlocks equation solving
python main.py
```

---

## Use the math engine in your own project

Copy the `core/` folder into your project, then:

```python
from core import solve_problem, evaluate, Memory

# ── Numeric expressions ─────────────────────────────────────────────
print(evaluate("sin(pi/6)"))            # 0.5
print(evaluate("factorial(10)"))        # 3628800
print(evaluate("nCr(10, 3)"))           # 120
print(evaluate("log10(1000)"))          # 3.0
print(evaluate("sin(30)", deg=True))    # 0.5  (degree mode)

# ── Equation solving (requires sympy) ──────────────────────────────
print(solve_problem("x^2 - 5x + 6 = 0"))
# x = 2
# x = 3

print(solve_problem("x^3 - 6x^2 + 11x = 6"))
# x = 1
# x = 2
# x = 3

# ── Calculus ────────────────────────────────────────────────────────
print(solve_problem("diff(sin(x^2))"))          # d/dx = 2*x*cos(x**2)
print(solve_problem("int(x^2, 0, 3)"))          # ∫ = 9
print(solve_problem("int(x^2)"))                # ∫ dx = x**3/3 + C
print(solve_problem("lim(sin(x)/x, x, 0)"))     # lim = 1

# ── Algebra ─────────────────────────────────────────────────────────
print(solve_problem("simplify((x^2-1)/(x-1))")) # simplify = x + 1
print(solve_problem("expand((x+1)^3)"))          # expand = x**3+3x**2+3x+1
print(solve_problem("factor(x^2-5x+6)"))         # factor = (x-2)*(x-3)

# ── Memory ──────────────────────────────────────────────────────────
m = Memory()
m.store(42.0)
m.add(8.0)
print(m.recall())   # 50.0
```

---

## Install sympy

```bash
pip install sympy
```

Without sympy the core can still evaluate any numeric expression.  
With sympy it additionally solves equations and does calculus.
