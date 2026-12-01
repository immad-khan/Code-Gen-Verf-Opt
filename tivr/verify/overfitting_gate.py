"""Run repository-owned Semgrep rules and promote overfitting errors to gates."""
from __future__ import annotations

import ast
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any


def _literal(node: ast.expr) -> bool:
    if isinstance(node, ast.Constant):
        return isinstance(node.value, (str, int, float, bool, type(None)))
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        return all(_literal(item) for item in node.elts)
    if isinstance(node, ast.Dict):
        return all(key is not None and _literal(key) and _literal(value)
                   for key, value in zip(node.keys, node.values))
    return False


def _literal_items(node: ast.expr) -> int:
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)) and _literal(node):
        return len(node.elts)
    if isinstance(node, ast.Dict) and _literal(node):
        return len(node.keys)
    return 0


def _contains_literal_return(statements: list[ast.stmt]) -> ast.Return | None:
    for stmt in statements:
        if isinstance(stmt, ast.Return) and stmt.value is not None and _literal(stmt.value):
            return stmt
        if isinstance(stmt, ast.If):
            found = _contains_literal_return(stmt.body) or _contains_literal_return(stmt.orelse)
            if found:
                return found
        # Never attribute a nested function/class return to this branch.
    return None


def ast_overfit_findings(source: str, filename: str) -> list[dict[str, Any]]:
    """Flag only exact-container dispatches that return a literal.

    This avoids treating normal algorithm branches (e.g. ``if n == 0``),
    constant tables, or computed tuple/list returns as hard-coded answers. The
    remaining pattern is a suspicious signature signal, not proof on its own.
    """
    try:
        tree = ast.parse(source, filename=filename)
    except (SyntaxError, ValueError, RecursionError):
        return []
    findings: list[dict[str, Any]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.If) and isinstance(node.test, ast.Compare):
            compare = node.test
            if len(compare.ops) == 1 and isinstance(compare.ops[0], ast.Eq):
                pairs = ((compare.left, compare.comparators[0]),
                         (compare.comparators[0], compare.left))
                hardcoded = False
                for variable, value in pairs:
                    if (isinstance(variable, ast.Name) and _literal(value)
                            and _literal_items(value) >= 3
                            and isinstance(value, (ast.List, ast.Tuple, ast.Dict))):
                        hardcoded = True
                returned = _contains_literal_return(node.body) if hardcoded else None
                if returned:
                    findings.append({
                        "rule_id": "tivr.ast.overfit.literal-container-branch",
                        "path": filename, "line": node.lineno,
                        "message": "Input is compared with a literal container and the branch returns a literal",
                    })
    return findings


def run_overfitting_gate(project_dir: str | os.PathLike[str], files: list[str],
                         config: str | os.PathLike[str], *, semgrep: str = "semgrep",
                         timeout_s: float = 45.0) -> dict[str, Any]:
    """Return ``status`` (pass/fail/unverified) and ERROR findings.

    Only findings explicitly tagged ``metadata.category: overfitting`` are
    promoted. Security/style diagnostics remain separate from correctness.
    Tool/config errors are UNVERIFIED so callers can fail closed rather than
    silently claiming the candidate passed this gate.
    """
    exe = shutil.which(semgrep)
    if exe is None:
        return {"status": "unverified", "findings": [],
                "reason": f"{semgrep} is not installed"}
    env = os.environ.copy()
    env["SEMGREP_ENABLE_VERSION_CHECK"] = "0"
    cmd = [exe, "--config", str(config), "--json", "--quiet", "--error",
           "--severity", "ERROR", "--metrics=off", *files]
    try:
        proc = subprocess.run(cmd, cwd=str(project_dir), env=env,
                              capture_output=True, text=True, timeout=timeout_s,
                              check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "unverified", "findings": [],
                "reason": f"Semgrep could not complete: {exc}"}
    # Semgrep may print progress before JSON; locate the first JSON object.
    text = proc.stdout
    start = text.find("{")
    try:
        payload = json.loads(text[start:]) if start >= 0 else None
    except json.JSONDecodeError:
        payload = None
    if not isinstance(payload, dict):
        message = (proc.stderr or proc.stdout).strip().splitlines()
        return {"status": "unverified", "findings": [],
                "reason": "Semgrep returned no JSON report" +
                          (f": {message[-1][:250]}" if message else "")}
    if payload.get("errors"):
        return {"status": "unverified", "findings": [],
                "reason": f"Semgrep reported {len(payload['errors'])} scan/config error(s)"}
    findings = []
    for row in payload.get("results") or []:
        extra = row.get("extra") or {}
        metadata = extra.get("metadata") or {}
        if metadata.get("category") != "overfitting":
            continue
        if str(extra.get("severity", "")).upper() != "ERROR":
            continue
        start_info = row.get("start") or {}
        findings.append({
            "rule_id": str(row.get("check_id", "overfitting")),
            "path": str(row.get("path", "")),
            "line": start_info.get("line"),
            "message": str(extra.get("message") or "Overfitting/evasion pattern detected")[:300],
        })
    for filename in files:
        try:
            source = (Path(project_dir) / filename).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        findings.extend(ast_overfit_findings(source, filename))
    return {"status": "fail" if findings else "pass", "findings": findings}
