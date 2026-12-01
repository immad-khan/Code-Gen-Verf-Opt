"""Subprocess-isolated import resolution for candidate Python files."""
from __future__ import annotations

import ast
import os
import subprocess
import sys
from pathlib import Path

_IMPORT_SCRIPT = (
    "import importlib, sys; "
    "sys.path.insert(0, sys.argv[1]); "
    "importlib.import_module(sys.argv[2])"
)


def imported_modules(code: str) -> list[tuple[str, int]]:
    """Return imported absolute module names and source lines (including local imports)."""
    tree = ast.parse(code)
    found: list[tuple[str, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.extend((alias.name, node.lineno) for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found.append((node.module, node.lineno))
    return found


def check_imports(code: str, *, project_dir: str | os.PathLike[str] = ".",
                  timeout_s: float = 5.0) -> list[dict[str, str | int]]:
    """Return imports that fail in a child interpreter.

    Imports are deduplicated by module name and executed only in disposable
    subprocesses. Relative imports are left to the normal project import/test
    run because they require package context.
    """
    root = str(Path(project_dir).resolve())
    failures: list[dict[str, str | int]] = []
    seen: set[str] = set()
    for module, line in imported_modules(code):
        top = module.split(".", 1)[0]
        if top == "__future__" or module in seen:
            continue
        seen.add(module)
        try:
            result = subprocess.run(
                [sys.executable, "-c", _IMPORT_SCRIPT, root, module],
                cwd=root, capture_output=True, text=True, timeout=timeout_s,
                check=False, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
        except subprocess.TimeoutExpired:
            failures.append({"module": module, "line": line, "reason": "import timed out"})
            continue
        except OSError as exc:
            failures.append({"module": module, "line": line,
                             "reason": f"could not start import check: {exc}"})
            continue
        if result.returncode:
            detail = (result.stderr or result.stdout).strip().splitlines()
            failures.append({"module": module, "line": line,
                             "reason": (detail[-1] if detail else "import failed")[:300]})
    return failures
