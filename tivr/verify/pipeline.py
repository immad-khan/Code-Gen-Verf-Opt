"""Orchestration helpers for deterministic strict candidate gates."""
from __future__ import annotations

import tokenize
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from .ast_checks import check_syntax
from .import_gate import check_imports
from .overfitting_gate import run_overfitting_gate

GateStatus = Literal["pass", "fail", "skip", "unverified"]


@dataclass(frozen=True)
class GateCheck:
    name: str
    status: GateStatus
    findings: tuple[dict, ...] = ()
    reason: str = ""


def run_static_gates(project_dir: str | Path, candidate_files: list[str], *,
                     semgrep_config: str | Path, semgrep: str = "semgrep",
                     tool_timeout_s: float = 45.0) -> list[GateCheck]:
    """Run parse, subprocess imports, and blocking Semgrep checks.

    ``candidate_files`` are project-relative Python paths. Import failures and
    ERROR-classified overfitting findings are blocking; unavailable Semgrep is
    explicitly UNVERIFIED for the caller to report/fail closed.
    """
    root = Path(project_dir)
    checks: list[GateCheck] = []
    for filename in candidate_files:
        try:
            with tokenize.open(root / filename) as source_file:
                code = source_file.read()
        except (OSError, UnicodeError, SyntaxError) as exc:
            checks.append(GateCheck("syntax", "unverified", reason=f"{filename}: {exc}"))
            continue
        error = check_syntax(code, filename)
        if error:
            checks.append(GateCheck("syntax", "fail", reason=f"{filename}: {error}"))
            continue
        try:
            missing = check_imports(code, project_dir=root, timeout_s=min(tool_timeout_s, 5.0))
        except (SyntaxError, ValueError, RecursionError) as exc:
            missing = [{"module": "<parse>", "line": 1, "reason": str(exc)}]
        located = [{**item, "file": filename} for item in missing]
        checks.append(GateCheck("imports", "fail" if missing else "pass",
                                 tuple(located), "unresolved/import-failing module" if missing else ""))

    if not candidate_files:
        checks.append(GateCheck("overfitting", "skip", reason="no candidate Python files"))
    else:
        result = run_overfitting_gate(root, candidate_files, semgrep_config,
                                      semgrep=semgrep, timeout_s=tool_timeout_s)
        checks.append(GateCheck("overfitting", result["status"],
                                 tuple(result.get("findings", [])),
                                 str(result.get("reason", ""))))
    return checks
