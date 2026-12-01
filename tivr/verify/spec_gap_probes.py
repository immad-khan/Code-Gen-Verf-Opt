"""Conservative spec-gap probes for explicit docstring constraints.

Only unambiguous, executable forms are synthesized. A probe is retained only
when it passes the original candidate and fails a targeted mutation of the
corresponding raise/return statement.
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

_RAISES = re.compile(
    r"raises\s+(ValueError|TypeError|KeyError)\s+(?:if|when)\s+(\w+)\s+"
    r"(?:is\s+)?(negative|less than zero|non-positive|<=\s*0)", re.I)
_NONE_EMPTY = re.compile(r"returns?\s+None\s+(?:if|when)\s+(\w+)\s+is\s+empty", re.I)
_RUNNER = r'''import builtins, importlib.util, sys
path, fn_name, args_json, mode, expected = sys.argv[1:]
spec = importlib.util.spec_from_file_location("candidate_probe", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
fn = getattr(module, fn_name)
kwargs = __import__("json").loads(args_json)
if mode == "raises":
    try:
        fn(**kwargs)
    except getattr(builtins, expected):
        raise SystemExit(0)
    except Exception:
        raise SystemExit(3)
    raise SystemExit(4)
result = fn(**kwargs)
raise SystemExit(0 if result is None else 5)
'''


def _default(node: ast.expr | None) -> tuple[bool, Any]:
    if node is None:
        return False, None
    try:
        return True, ast.literal_eval(node)
    except (ValueError, TypeError):
        return False, None


def extract_spec_probes(code: str) -> list[dict[str, Any]]:
    """Extract supported Raises/returns-None contracts from function docstrings."""
    tree = ast.parse(code)
    probes: list[dict[str, Any]] = []
    for node in ast.walk(tree):
        # Awaitables and positional-only/variadic signatures need richer call
        # synthesis; skip rather than generate a misleading probe.
        if not isinstance(node, ast.FunctionDef) or node.args.posonlyargs or node.args.vararg or node.args.kwarg:
            continue
        doc = ast.get_docstring(node) or ""
        positional = [*node.args.posonlyargs, *node.args.args]
        defaults = [None] * (len(positional) - len(node.args.defaults)) + list(node.args.defaults)
        kw_defaults = dict(zip((a.arg for a in node.args.kwonlyargs), node.args.kw_defaults))
        initial: dict[str, Any] = {}
        supported = True
        for arg, default, is_kw in [*((a, d, False) for a, d in zip(positional, defaults)),
                                    *((a, kw_defaults.get(a.arg), True) for a in node.args.kwonlyargs)]:
            exists, value = _default(default)
            if exists:
                initial[arg.arg] = value
                continue
            ann = ast.unparse(arg.annotation) if arg.annotation else ""
            if ann in ("int", "float"):
                initial[arg.arg] = 1
            elif ann in ("str",):
                initial[arg.arg] = "x"
            elif ann.startswith(("list", "List")):
                initial[arg.arg] = []
            elif ann in ("bool",):
                initial[arg.arg] = True
            else:
                supported = False
                break
        if not supported:
            continue
        for match in _RAISES.finditer(doc):
            exc, arg, condition = match.groups()
            if arg not in initial:
                continue
            args = dict(initial)
            args[arg] = -1
            probes.append({"function": node.name, "args": args, "mode": "raises",
                           "expected": exc, "target": arg, "kind": "raise"})
        for match in _NONE_EMPTY.finditer(doc):
            (arg,) = match.groups()
            if arg not in initial:
                continue
            args = dict(initial)
            args[arg] = "" if isinstance(args[arg], str) else []
            probes.append({"function": node.name, "args": args, "mode": "none",
                           "expected": "None", "target": arg, "kind": "none"})
    return probes


def _run_probe(code: str, probe: dict[str, Any], *, timeout_s: float = 3.0) -> bool:
    with tempfile.TemporaryDirectory(prefix="tivr_spec_probe_") as td:
        path = Path(td) / "solution.py"
        path.write_text(code, encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-c", _RUNNER, str(path), probe["function"],
                 json.dumps(probe["args"]), probe["mode"], probe["expected"]],
                cwd=td, capture_output=True, timeout=timeout_s, check=False)
        except (OSError, subprocess.TimeoutExpired):
            return False
        return proc.returncode == 0


def _mutate_target(code: str, probe: dict[str, Any]) -> str | None:
    tree = ast.parse(code)
    fn = next((n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and n.name == probe["function"]), None)
    if fn is None:
        return None
    lines = code.splitlines(keepends=True)
    candidates = [n for n in ast.walk(fn) if isinstance(n, ast.Raise)] if probe["kind"] == "raise" else [
        n for n in ast.walk(fn) if isinstance(n, ast.Return) and isinstance(n.value, ast.Constant)
        and n.value.value is None]
    if not candidates:
        return None
    target = candidates[0]
    idx = target.lineno - 1
    line = lines[idx]
    indent = line[:len(line) - len(line.lstrip())]
    replacement = "pass\n" if probe["kind"] == "raise" else "return '__TIVR_MUTANT__'\n"
    lines[idx] = indent + replacement
    return "".join(lines)


def validate_probe(probe: dict[str, Any], code: str, mutant_code: str | None = None) -> bool:
    """A probe is validated only if original passes and targeted mutant fails."""
    mutant = mutant_code if mutant_code is not None else _mutate_target(code, probe)
    return bool(mutant is not None and _run_probe(code, probe) and not _run_probe(mutant, probe))


def validated_spec_probes(code: str) -> list[dict[str, Any]]:
    """Return probes that pass a mutation self-check against this candidate."""
    return [probe for probe in extract_spec_probes(code) if validate_probe(probe, code)]


def generate_probe_tests(probes: list[dict[str, Any]]) -> str | None:
    """Generate pytest tests for mutation-validated probes."""
    if not probes:
        return None
    lines = ["import pytest", "import solution", ""]
    for i, probe in enumerate(probes):
        call = f"solution.{probe['function']}(**{probe['args']!r})"
        if probe["mode"] == "raises":
            lines += [f"def test_spec_probe_{i}():", f"    with pytest.raises({probe['expected']}):",
                      f"        {call}", ""]
        else:
            lines += [f"def test_spec_probe_{i}():", f"    assert {call} is None", ""]
    return "\n".join(lines)
