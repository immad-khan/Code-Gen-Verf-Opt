"""Cheap syntax checks for candidate Python source."""
from __future__ import annotations

import ast


def check_syntax(code: str, filename: str = "solution.py") -> str | None:
    """Return a syntax error message, or ``None`` when the source parses."""
    try:
        ast.parse(code, filename=filename)
    except (SyntaxError, ValueError, RecursionError) as exc:
        return f"{type(exc).__name__}: {exc}"
    return None
