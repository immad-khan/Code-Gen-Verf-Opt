"""Strict supplementary gates used by the web verification endpoint.

The web API calls this module directly; these checks are not CLI-only. Every
reported gate has an explicit pass/fail/skip/unverified outcome. Only explicit
prompt relations are turned into metamorphic tests.
"""
from __future__ import annotations

import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from tivr.verify.metamorphic import generate_metamorphic_tests
from tivr.verify.overfitting_gate import run_overfitting_gate
from tivr.verify.spec_gap_probes import mutation_validated_spec_probes, generate_probe_tests


_ROOT = Path(__file__).resolve().parents[1]
_RULES = _ROOT / "tivr" / "verification_rules.yaml"
_SKIP_NAMES = {"conftest.py", "test_solution.py", "solution_test.py"}


def _is_test(path: Path) -> bool:
    return path.name in _SKIP_NAMES or path.name.startswith("test_") or path.name.endswith("_test.py")


def _candidate_files(project: Path) -> list[str]:
    return [path.relative_to(project).as_posix() for path in sorted(project.rglob("*.py"))
            if not _is_test(path) and not any(part.startswith(".") for part in path.relative_to(project).parts)]


def _copy_sources(project: Path, destination: Path, candidates: list[str], function: str | None) -> str | None:
    found_module: str | None = None
    for relative in candidates:
        source_path = project / relative
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_path, target)
        if function:
            try:
                tree = ast.parse(source_path.read_text(encoding="utf-8"))
                if any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == function
                       for node in ast.walk(tree)):
                    found_module = relative
            except (OSError, UnicodeError, SyntaxError, ValueError):
                pass
    if found_module and Path(found_module).name != "solution.py":
        shutil.copyfile(destination / found_module, destination / "solution.py")
    return found_module


def _run_generated_test(project: Path, source: str, timeout_s: float = 20.0) -> dict[str, Any]:
    """Run one generated pytest module with trusted config and plugin autoload disabled."""
    test_path = project / "test_tivr_web_gate.py"
    config_path = project / ".tivr_web_pytest.ini"
    runner_path = project / ".tivr_web_pytest_runner.py"
    test_path.write_text(source, encoding="utf-8")
    config_path.write_text("[pytest]\n", encoding="utf-8")
    runner_path.write_text("""import os, sys\nos.environ['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1'\nos.environ['PYTEST_ADDOPTS']=''\nos.environ['PYTEST_PLUGINS']=''\nimport pytest\nconfig, root, test = sys.argv[1:4]\nraise SystemExit(pytest.main(['-c', config, '--rootdir='+root, '--confcutdir='+root, '--noconftest', '-p', 'no:cacheprovider', '--tb=short', '-q', test]))\n""", encoding="utf-8")
    env = dict(os.environ)
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    env["PYTEST_ADDOPTS"] = ""
    env["PYTEST_PLUGINS"] = ""
    env["PYTHONPATH"] = str(project) + os.pathsep + str(_ROOT)
    try:
        result = subprocess.run([sys.executable, "-I", str(runner_path), str(config_path),
                                 str(project), str(test_path)], cwd=project, env=env,
                                capture_output=True, text=True, timeout=timeout_s, check=False)
    except subprocess.TimeoutExpired:
        return {"status": "unverified", "details": f"Generated pytest gate exceeded {timeout_s:g}s and was terminated."}
    except OSError as exc:
        return {"status": "unverified", "details": f"Could not start generated pytest gate: {exc}"}
    output = (result.stdout + "\n" + result.stderr).strip()
    if "No module named 'pytest'" in output or "No module named 'hypothesis'" in output:
        return {"status": "unverified", "details": output[-1200:] or "Required test dependency is unavailable."}
    if result.returncode == 0:
        status = "pass"
    elif result.returncode == 1:
        status = "fail"
    elif result.returncode == 5:
        status = "skip"
    else:
        status = "unverified"
    return {"status": status,
            "details": output[-2400:] or f"pytest exited {result.returncode}"}


def _prompt_relation(prompt: str, function: str, source: str, signature: str | None) -> list[dict[str, Any]]:
    """Infer only conservative, explicitly stated transformation relations."""
    text = prompt.lower()
    try:
        tree = ast.parse(source)
        node = next(n for n in ast.walk(tree)
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == function)
    except (StopIteration, SyntaxError, ValueError):
        return []
    args = list(node.args.args)
    if not args:
        return []
    arg = args[0].arg
    ann = ast.unparse(args[0].annotation) if args[0].annotation else ""
    strategy = "list_int" if ann.replace(" ", "").lower() in {"list[int]", "list[int]"} else None
    if strategy is None:
        # Prompt examples are concrete evidence for the input shape, not a guessed type.
        from tivr.verify.spec_gap_probes import _prompt_example_args
        example = _prompt_example_args(prompt, function)
        value = example.get("__pos_0")
        if isinstance(value, list) and value and all(isinstance(item, int) and not isinstance(item, bool) for item in value):
            strategy = "list_int"
    if strategy is None:
        return []

    if re.search(r"(?:square|cube|transform|map).{0,60}(?:each|every)\s+(?:number|element|item)|"
                 r"(?:each|every)\s+(?:number|element|item).{0,60}(?:square|cube|transform)", text):
        return [{"function": function, "arguments": {arg: strategy},
                 "kind": "list_concatenation_homomorphism"}]
    if re.search(r"permutation invariant|order (?:does not|doesn't) matter|regardless of (?:the )?order", text):
        return [{"function": function, "arguments": {arg: strategy}, "kind": "permutation_invariant"}]
    if re.search(r"revers(?:e|ing) (?:the )?(?:result )?twice|reverse involution", text):
        return [{"function": function, "arguments": {arg: strategy}, "kind": "reverse_involution"}]
    if re.search(r"adding (?:a )?zero (?:does not|doesn't) change|sum-add-zero", text):
        return [{"function": function, "arguments": {arg: strategy}, "kind": "sum_add_zero"}]
    if len(args) == 2 and re.search(r"commutative|order of arguments does not matter", text):
        second = args[1].arg
        return [{"function": function, "arguments": {arg: strategy, second: strategy}, "kind": "commutative"}]
    return []


def run_web_gates(project_dir: str, prompt: str = "", function: str = "", signature: str = "",
                  semgrep: str = "semgrep") -> dict[str, Any]:
    project = Path(project_dir).resolve()
    candidates = _candidate_files(project)
    report: dict[str, Any] = {
        "overfitting": {"status": "skip", "details": "No candidate Python files."},
        "specGap": {"status": "skip", "details": "No mutation-validated specification probes were derived."},
        "metamorphic": {"status": "skip", "details": "No supported explicit metamorphic relation was found in the task prompt."},
    }
    if not candidates:
        return report

    overfit = run_overfitting_gate(project, candidates, _RULES, semgrep=semgrep)
    report["overfitting"] = {
        "status": overfit["status"],
        "details": overfit.get("reason") or (f"{len(overfit.get('findings', []))} overfitting finding(s)." if overfit.get("findings") else "No blocking overfitting patterns found."),
        "findings": list(overfit.get("findings", [])),
    }

    main_function = function.strip() or None
    main_source = ""
    main_file = None
    for relative in candidates:
        code = (project / relative).read_text(encoding="utf-8", errors="replace")
        if main_function:
            try:
                tree = ast.parse(code)
                if any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == main_function
                       for node in ast.walk(tree)):
                    main_source, main_file = code, relative
                    break
            except SyntaxError:
                continue
        elif main_source == "":
            main_source, main_file = code, relative
            try:
                tree = ast.parse(code)
                first = next(node for node in ast.walk(tree)
                             if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)))
                main_function = first.name
            except (SyntaxError, StopIteration):
                pass
    if not main_source or not main_function:
        reason = "No task function could be matched; specification and function-level metamorphic probes are not applicable."
        report["specGap"] = {"status": "skip", "details": reason}
        report["metamorphic"] = {"status": "skip", "details": reason}
        return report

    try:
        # Use explicit supported contracts as direct candidate checks. Do not
        # validate a probe by requiring the candidate to pass it first—that
        # would silently discard exactly the spec violations the gate should catch.
        probes = mutation_validated_spec_probes(main_source, prompt or None, main_function)
        generated = generate_probe_tests(probes)
        if generated:
            with tempfile.TemporaryDirectory(prefix="tivr_web_spec_") as temp:
                gate_project = Path(temp)
                _copy_sources(project, gate_project, candidates, main_function)
                outcome = _run_generated_test(gate_project, generated)
            report["specGap"] = {"status": outcome["status"],
                                 "details": f"Ran {len(probes)} explicit-contract prompt/docstring probe(s). {outcome['details']}"}
    except (OSError, UnicodeError, SyntaxError, ValueError, RecursionError) as exc:
        report["specGap"] = {"status": "unverified", "details": f"Specification probe harness error: {type(exc).__name__}: {exc}"}

    try:
        relations = _prompt_relation(prompt, main_function, main_source, signature or None)
        metamorphic_source = generate_metamorphic_tests(relations)
        if metamorphic_source:
            with tempfile.TemporaryDirectory(prefix="tivr_web_mr_") as temp:
                gate_project = Path(temp)
                _copy_sources(project, gate_project, candidates, main_function)
                outcome = _run_generated_test(gate_project, metamorphic_source)
            report["metamorphic"] = {"status": outcome["status"],
                                     "details": f"Ran {len(relations)} prompt-derived metamorphic relation(s). {outcome['details']}"}
    except (OSError, UnicodeError, SyntaxError, ValueError, RecursionError) as exc:
        report["metamorphic"] = {"status": "unverified", "details": f"Metamorphic test harness error: {type(exc).__name__}: {exc}"}
    return report


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"error": "expected configuration JSON path"}))
        return 2
    try:
        config = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        report = run_web_gates(config["projectDir"], config.get("prompt", ""),
                                config.get("function", ""), config.get("signature", ""),
                                config.get("semgrep", "semgrep"))
        print(json.dumps(report, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
