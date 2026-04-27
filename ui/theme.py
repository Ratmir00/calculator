"""
ui/theme.py
───────────
All visual constants for the scientific calculator UI.
Edit this file to re-skin the application.
"""

# ── Palette ───────────────────────────────────────────────────────────────────
BG       = "#0d0f14"
SURFACE  = "#161a24"
SURFACE2 = "#1e2333"
BORDER   = "#2a3050"

ACCENT   = "#00d4ff"
ACCENT2  = "#7b61ff"
ACCENT3  = "#ff6b9d"

TEXT     = "#e8eaf6"
TEXT_DIM = "#6b7498"
TEXT_MUT = "#3d4566"

SUCCESS  = "#00e5a0"
WARNING  = "#ffb347"
ERROR    = "#ff4b6e"

# ── Typography ────────────────────────────────────────────────────────────────
FONT_MONO    = ("Courier New", 13)
FONT_DISPLAY = ("Courier New", 28, "bold")
FONT_SM_DISP = ("Courier New", 14)
FONT_BTN     = ("Courier New", 12, "bold")
FONT_BTN_SM  = ("Courier New", 10, "bold")
FONT_LABEL   = ("Courier New",  9)
FONT_HIST    = ("Courier New", 10)

# ── Button colour map  (type → (bg, fg)) ──────────────────────────────────────
BUTTON_COLORS: dict[str, tuple[str, str]] = {
    "dig":   (SURFACE2, TEXT),
    "op":    (SURFACE,  ACCENT),
    "fn":    (SURFACE,  ACCENT2),
    "sym":   (SURFACE,  SUCCESS),
    "clr":   ("#1a0a10", ERROR),
    "paren": (SURFACE,  WARNING),
    "mem":   (SURFACE,  TEXT_DIM),
    "eq":    (ACCENT,   BG),
}
