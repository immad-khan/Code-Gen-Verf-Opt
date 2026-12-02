"""Verified complexity & runtime optimization stage for TIVR candidates.

Wraps the deterministic 40-rule AST + neural cost-guided Python optimizer
(``src/optimizer/python_engine/engine.py``) with TIVR's :class:`ProjectVerifier`
so optimization satisfies three explicit safety gates:

1. **Pre-condition**: Baseline candidate must pass :class:`ProjectVerifier`
   (never optimize broken or unverified code).
2. **Engine gate**: Optimizer must complete ``final_verification_ok`` (strict
   randomized differential parity) and ``benchmark_trustworthy`` (A/A control
   noise within 5%) with at least one claimed per-function speedup ``ratio > 1``.
3. **Post-condition**: The optimized candidate is re-verified through the exact
   same :class:`ProjectVerifier` oracle (locked pytest + optional differential,
   PBT, metamorphic, and strict gates) before replacing the baseline.

Supports both single-candidate optimization and bidirectional run-directory
evaluation across **Round-0 passing programs** (``generation_cache.json``) and
**Repaired passing programs** (``programs.jsonl`` + ``trajectories.jsonl``).
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
from typing import Any, Mapping

from .run_benchmark import read_tasks
from .verifier import ProjectVerifier

REPO_ROOT = Path(__file__).resolve().parents[1]
ENGINE_PATH = REPO_ROOT / "src" / "optimizer" / "python_engine" / "engine.py"

STATUS_APPLIED = "applied"
STATUS_UNCHANGED = "unchanged"
STATUS_REJECTED_ENGINE = "rejected_by_engine"
STATUS_REJECTED_VERIFIER = "rejected_by_verifier"
STATUS_SKIPPED_UNVERIFIED = "skipped_unverified_baseline"
STATUS_ENGINE_ERROR = "engine_error"


@dataclass(frozen=True)
class CandidateOptimizationResult:
    status: str
    changed_applied: bool
    baseline_code: str
    final_code: str
    static_before: str | None
    static_after: str | None
    best_speedup_ratio: float | None
    best_function: str | None
    applied_rules: tuple[str, ...]
    message: str
    engine_result: Mapping[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "changed_applied": self.changed_applied,
            "static_before": self.static_before,
            "static_after": self.static_after,
            "best_speedup_ratio": self.best_speedup_ratio,
            "best_function": self.best_function,
            "applied_rules": list(self.applied_rules),
            "message": self.message,
            "final_code": self.final_code,
        }


def has_verified_speedup(engine_result: Mapping[str, Any]) -> bool:
    """Mirror of ``src/optimizer/verificationIntegration.ts::hasVerifiedPerformanceImprovement``."""
    if not isinstance(engine_result, Mapping):
        return False
    if engine_result.get("ok") is not True:
        return False
    if engine_result.get("changed") is not True or engine_result.get("identical") is True:
        return False
    protocol = engine_result.get("protocol")
    if not isinstance(protocol, Mapping):
        return False
    if protocol.get("final_verification_ok") is not True:
        return False
    if protocol.get("benchmark_trustworthy") is not True:
        return False
    per_fn = engine_result.get("per_function")
    if not isinstance(per_fn, list):
        return False
    return any(
        isinstance(row, Mapping)
        and row.get("claimed") is True
        and isinstance(row.get("ratio"), (int, float))
        and float(row["ratio"]) > 1.0
        for row in per_fn
    )


def run_engine(
    code: str,
    *,
    stdin: str = "",
    hints: str = "",
    timeout_s: float = 60.0,
    python: str | None = None,
    engine_path: Path | None = None,
) -> dict[str, Any]:
    """Run ``engine.py`` in an isolated subprocess and parse its JSON output."""
    target_engine = engine_path or ENGINE_PATH
    if not target_engine.is_file():
        return {"ok": False, "error": f"Optimizer engine not found at {target_engine}"}

    exe = python or sys.executable
    with tempfile.TemporaryDirectory(prefix="tivr_opt_") as work_dir:
        cmd = [exe, "-I", str(target_engine), "-", "--stdin", stdin, "--hints", hints]
        try:
            proc = subprocess.run(
                cmd,
                input=code,
                cwd=work_dir,
                capture_output=True,
                text=True,
                timeout=timeout_s,
                check=False,
                env={"PATH": os.environ.get("PATH", ""), "PYTHONHASHSEED": "0"},
            )
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Optimizer engine exceeded {timeout_s:g}s timeout"}
        except OSError as exc:
            return {"ok": False, "error": f"Failed to start optimizer engine: {exc}"}

        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()[-600:]
            return {"ok": False, "error": f"Optimizer exited {proc.returncode}: {detail}"}

        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        raw_json = lines[-1] if lines else ""
        try:
            parsed = json.loads(raw_json)
        except json.JSONDecodeError as exc:
            return {"ok": False, "error": f"Invalid optimizer JSON payload: {exc}"}
        if not isinstance(parsed, dict):
            return {"ok": False, "error": "Optimizer payload was not a JSON object"}
        return parsed


def _extract_summary_fields(engine_result: Mapping[str, Any]) -> tuple[
    str | None, str | None, float | None, str | None, tuple[str, ...]
]:
    orig_static = ((engine_result.get("original") or {}).get("static") or {}).get("overall")
    opt_static = ((engine_result.get("optimized") or {}).get("static") or {}).get("overall")
    claimed = [
        row for row in (engine_result.get("per_function") or [])
        if isinstance(row, Mapping) and row.get("claimed") is True and isinstance(row.get("ratio"), (int, float))
    ]
    claimed.sort(key=lambda r: float(r["ratio"]), reverse=True)
    best_ratio = float(claimed[0]["ratio"]) if claimed else None
    best_fn = str(claimed[0].get("name")) if claimed and claimed[0].get("name") else None
    applied_rules = tuple(
        str(c.get("rule") or c.get("title") or "pass")
        for c in (engine_result.get("changes") or [])
        if isinstance(c, Mapping) and c.get("status") == "applied"
    )
    return (
        str(orig_static) if orig_static is not None else None,
        str(opt_static) if opt_static is not None else None,
        best_ratio,
        best_fn,
        applied_rules,
    )


def optimize_verified_candidate(
    code: str,
    hidden_tests: str,
    *,
    verifier: ProjectVerifier | None = None,
    verification_spec: Mapping[str, Any] | None = None,
    stdin: str = "",
    hints: str = "",
    timeout_s: float = 60.0,
) -> CandidateOptimizationResult:
    """Execute the 3-gate verified optimization contract on one Python candidate."""
    active_verifier = verifier or ProjectVerifier(advisory=False, strict_gates=False)

    baseline_report = active_verifier.verify_candidate(
        code, hidden_tests, had_code_block=True, verification_spec=verification_spec
    )
    if not baseline_report.complete() or not baseline_report.gate_passed() or not baseline_report.tests_passed:
        return CandidateOptimizationResult(
            status=STATUS_SKIPPED_UNVERIFIED,
            changed_applied=False,
            baseline_code=code,
            final_code=code,
            static_before=None,
            static_after=None,
            best_speedup_ratio=None,
            best_function=None,
            applied_rules=(),
            message="Baseline candidate did not pass verification; optimization skipped.",
        )

    engine_res = run_engine(code, stdin=stdin, hints=hints, timeout_s=timeout_s)
    if engine_res.get("ok") is not True:
        return CandidateOptimizationResult(
            status=STATUS_ENGINE_ERROR,
            changed_applied=False,
            baseline_code=code,
            final_code=code,
            static_before=None,
            static_after=None,
            best_speedup_ratio=None,
            best_function=None,
            applied_rules=(),
            message=str(engine_res.get("error") or "Optimizer engine error."),
            engine_result=engine_res,
        )

    static_before, static_after, best_ratio, best_fn, applied_rules = _extract_summary_fields(engine_res)
    opt_code = str(((engine_res.get("optimized") or {}).get("code")) or code)

    if not has_verified_speedup(engine_res):
        changed_raw = bool(engine_res.get("changed")) and opt_code != code
        return CandidateOptimizationResult(
            status=STATUS_REJECTED_ENGINE if changed_raw else STATUS_UNCHANGED,
            changed_applied=False,
            baseline_code=code,
            final_code=code,
            static_before=static_before,
            static_after=static_before,
            best_speedup_ratio=None,
            best_function=None,
            applied_rules=(),
            message=(
                "Candidate rewrite did not clear differential + A/A benchmark thresholds; baseline retained."
                if changed_raw
                else "No faster verified rewrite matched; baseline retained."
            ),
            engine_result=engine_res,
        )

    reverify = active_verifier.verify_candidate(
        opt_code, hidden_tests, had_code_block=True, verification_spec=verification_spec
    )
    if not reverify.complete() or not reverify.gate_passed() or not reverify.tests_passed:
        return CandidateOptimizationResult(
            status=STATUS_REJECTED_VERIFIER,
            changed_applied=False,
            baseline_code=code,
            final_code=code,
            static_before=static_before,
            static_after=static_before,
            best_speedup_ratio=None,
            best_function=None,
            applied_rules=(),
            message="Post-optimization ProjectVerifier check failed; baseline retained.",
            engine_result=engine_res,
        )

    return CandidateOptimizationResult(
        status=STATUS_APPLIED,
        changed_applied=True,
        baseline_code=code,
        final_code=opt_code,
        static_before=static_before,
        static_after=static_after,
        best_speedup_ratio=best_ratio,
        best_function=best_fn,
        applied_rules=applied_rules,
        message=(
            f"Applied {len(applied_rules)} rewrite(s); ProjectVerifier passed"
            + (f" ({best_ratio:.2f}x on {best_fn})." if best_ratio and best_fn else ".")
        ),
        engine_result=engine_res,
    )


def _load_repaired_passing_codes(run_dir: Path) -> dict[str, str]:
    """Return ``{task_id: passing_code}`` for tasks repaired during ``run_benchmark``."""
    programs_path = run_dir / "programs.jsonl"
    traj_path = run_dir / "trajectories.jsonl"
    if not programs_path.is_file() or not traj_path.is_file():
        return {}

    repaired_ids: set[str] = set()
    for line in programs_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if "PASS" in (row.get("states") or []):
            repaired_ids.add(str(row["task_id"]))

    latest_code: dict[str, str] = {}
    for line in traj_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        tid = str(row.get("task_id") or "")
        if tid in repaired_ids and isinstance(row.get("code"), str):
            latest_code[tid] = row["code"]
    return latest_code


def optimize_run_directory(
    run_dir: Path,
    dataset_path: Path,
    *,
    strict_gates: bool = False,
    timeout_s: float = 60.0,
) -> dict[str, Any]:
    """Optimize both Round-0 verified candidates and Repaired verified candidates."""
    tasks = read_tasks(dataset_path)
    verifier = ProjectVerifier(advisory=False, strict_gates=strict_gates)

    manifest_path = run_dir / "manifest.json"
    cache_path = run_dir / "generation_cache.json"
    if not cache_path.is_file() and manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        recorded = ((manifest.get("generation_cache") or {}).get("path"))
        if recorded and Path(recorded).is_file():
            cache_path = Path(recorded)

    round0_codes: dict[str, str] = {}
    if cache_path.is_file():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
        for entry in cache.get("entries") or []:
            if (entry.get("hidden") or {}).get("passed") is True and entry["task_id"] in tasks:
                round0_codes[str(entry["task_id"])] = str(entry.get("code") or "")

    repaired_codes = {
        tid: code for tid, code in _load_repaired_passing_codes(run_dir).items() if tid in tasks
    }

    records: list[dict[str, Any]] = []
    for cohort, mapping in (("round0_verified", round0_codes), ("repaired_verified", repaired_codes)):
        for task_id, code in sorted(mapping.items()):
            task = tasks[task_id]
            outcome = optimize_verified_candidate(
                code,
                task["hidden_tests"],
                verifier=verifier,
                verification_spec=task.get("verification"),
                hints=task.get("prompt", ""),
                timeout_s=timeout_s,
            )
            records.append({"task_id": task_id, "cohort": cohort, **outcome.to_dict()})

    out_jsonl = run_dir / "optimized_programs.jsonl"
    out_jsonl.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
        encoding="utf-8",
    )

    def _summarize(subset: list[dict[str, Any]]) -> dict[str, Any]:
        ratios = [
            float(r["best_speedup_ratio"])
            for r in subset
            if r["status"] == STATUS_APPLIED and isinstance(r.get("best_speedup_ratio"), (int, float))
        ]
        cx_improved = sum(
            1
            for r in subset
            if r["status"] == STATUS_APPLIED
            and r.get("static_before")
            and r.get("static_after")
            and r["static_before"] != r["static_after"]
        )
        return {
            "eligible_verified": len(subset),
            "applied": sum(1 for r in subset if r["status"] == STATUS_APPLIED),
            "unchanged": sum(1 for r in subset if r["status"] == STATUS_UNCHANGED),
            "rejected_by_engine": sum(1 for r in subset if r["status"] == STATUS_REJECTED_ENGINE),
            "rejected_by_verifier": sum(1 for r in subset if r["status"] == STATUS_REJECTED_VERIFIER),
            "complexity_improved": cx_improved,
            "median_speedup_ratio": round(statistics.median(ratios), 3) if ratios else None,
            "max_speedup_ratio": round(max(ratios), 3) if ratios else None,
        }

    summary = {
        "schema": "tivr.optimization_summary.v1",
        "overall": _summarize(records),
        "round0_verified": _summarize([r for r in records if r["cohort"] == "round0_verified"]),
        "repaired_verified": _summarize([r for r in records if r["cohort"] == "repaired_verified"]),
    }
    (run_dir / "optimization_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m tivr.optimize",
        description="Run TIVR-verified AST & runtime optimization on a file or benchmark run directory.",
    )
    parser.add_argument("--code-file", type=Path, help="Path to candidate Python file")
    parser.add_argument("--tests-file", type=Path, help="Path to pytest suite file")
    parser.add_argument("--run-dir", type=Path, help="Completed tivr.run_benchmark run directory")
    parser.add_argument("--dataset", type=Path, help="Task JSONL dataset (with --run-dir)")
    parser.add_argument("--stdin", default="", help="Optional stdin for standalone file mode")
    parser.add_argument("--hints", default="", help="Optional shape hints for standalone file mode")
    parser.add_argument("--strict-gates", action="store_true", help="Enable Semgrep/import strict gates")
    parser.add_argument("--timeout", type=float, default=60.0, help="Optimizer engine timeout seconds")
    parser.add_argument("--out", type=Path, help="Optional JSON output path in standalone file mode")
    args = parser.parse_args(argv)

    if args.run_dir:
        if not args.dataset:
            parser.error("--dataset is required when --run-dir is supplied")
        summary = optimize_run_directory(
            args.run_dir, args.dataset, strict_gates=args.strict_gates, timeout_s=args.timeout
        )
        print(json.dumps(summary, indent=2))
        return 0

    if args.code_file and args.tests_file:
        verifier = ProjectVerifier(advisory=False, strict_gates=args.strict_gates)
        res = optimize_verified_candidate(
            args.code_file.read_text(encoding="utf-8"),
            args.tests_file.read_text(encoding="utf-8"),
            verifier=verifier,
            stdin=args.stdin,
            hints=args.hints,
            timeout_s=args.timeout,
        )
        payload = json.dumps(res.to_dict(), indent=2)
        if args.out:
            args.out.write_text(payload + "\n", encoding="utf-8")
        else:
            print(payload)
        return 0

    parser.error("Provide either (--code-file and --tests-file) or (--run-dir and --dataset)")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
