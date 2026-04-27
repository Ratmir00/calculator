"""
core/memory.py
──────────────
Simple calculator memory (MC / MR / M+ / M− / MS).

Usage:
    from core.memory import Memory
    m = Memory()
    m.store(42.0)
    print(m.recall())   # 42.0
    m.add(8.0)
    print(m.recall())   # 50.0
"""


class Memory:
    """Single-slot floating-point calculator memory."""

    def __init__(self) -> None:
        self._value: float = 0.0

    # ── Commands ──────────────────────────────────────────────────────────────

    def clear(self) -> None:
        """MC – clear memory to 0."""
        self._value = 0.0

    def recall(self) -> float:
        """MR – return stored value."""
        return self._value

    def store(self, value: float) -> None:
        """MS – overwrite memory with *value*."""
        self._value = float(value)

    def add(self, value: float) -> None:
        """M+ – add *value* to memory."""
        self._value += float(value)

    def subtract(self, value: float) -> None:
        """M– – subtract *value* from memory."""
        self._value -= float(value)

    # ── Dunder ────────────────────────────────────────────────────────────────

    def __float__(self) -> float:
        return self._value

    def __repr__(self) -> str:
        return f"Memory({self._value})"

    def __str__(self) -> str:
        v = self._value
        if v == int(v):
            return str(int(v))
        return f"{v:.10g}"
