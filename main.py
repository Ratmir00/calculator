"""
main.py
───────
Entry point for the Scientific Calculator desktop app.

Run with:
    python main.py
"""

import sys
import os

# Allow running from the repo root regardless of cwd
sys.path.insert(0, os.path.dirname(__file__))

from ui.app import App


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
