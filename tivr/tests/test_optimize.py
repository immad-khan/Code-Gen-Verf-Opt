"""Tests for tivr.optimize (3-gate verified optimization + bidirectional run_dir integration)."""
from __future__ import annotations

import json
from pathlib import Path

from tivr.optimize import (
    STATUS_APPLIED,
    STATUS_SKIPPED_UNVERIFIED,
    STATUS_UNCHANGED,
    has_verified_speedup,
    optimize_run_directory,
    optimize_verified_candidate,
)


QUADRATIC_MAX_SUBARRAY = """\
def max_subarray(nums: list[int]) -> int:
    best = nums[0]
    for i in range(len(nums)):
        s = 0
        for j in range(i, len(nums)):
            s += nums[j]
            if s > best:
                best = s
    return best
"""

MAX_SUBARRAY_TESTS = """\
from solution import max_subarray

def test_basic():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-5, -2, -9]) == -2
    assert max_subarray([7]) == 7
"""


def test_skips_unverified_failing_baseline() -> None:
    broken = "def max_subarray(nums):\n    return 0\n"
    res = optimize_verified_candidate(broken, MAX_SUBARRAY_TESTS)
    assert res.status == STATUS_SKIPPED_UNVERIFIED
    assert res.changed_applied is False
    assert res.final_code == broken


def test_optimizes_verified_quadratic_candidate_and_reverifies() -> None:
    res = optimize_verified_candidate(QUADRATIC_MAX_SUBARRAY, MAX_SUBARRAY_TESTS)
    assert res.status == STATUS_APPLIED
    assert res.changed_applied is True
    assert res.static_before == "O(n²)"
    assert res.static_after == "O(n)"
    assert res.best_speedup_ratio is not None and res.best_speedup_ratio > 1.0
    assert res.final_code != QUADRATIC_MAX_SUBARRAY


def test_leaves_already_optimal_verified_code_unchanged() -> None:
    optimal = "def add_pair(a: int, b: int) -> int:\n    return a + b\n"
    tests = "from solution import add_pair\n\ndef test_add():\n    assert add_pair(2, 3) == 5\n"
    res = optimize_verified_candidate(optimal, tests)
    assert res.status == STATUS_UNCHANGED
    assert res.changed_applied is False
    assert res.final_code == optimal


def test_has_verified_speedup_requires_all_trust_flags() -> None:
    good = {
        "ok": True,
        "changed": True,
        "identical": False,
        "protocol": {"final_verification_ok": True, "benchmark_trustworthy": True},
        "per_function": [{"name": "f", "claimed": True, "ratio": 4.2}],
    }
    assert has_verified_speedup(good) is True
    assert has_verified_speedup({**good, "identical": True}) is False
    assert has_verified_speedup({**good, "protocol": {"final_verification_ok": False, "benchmark_trustworthy": True}}) is False
    assert has_verified_speedup({**good, "per_function": [{"name": "f", "claimed": False, "ratio": 4.2}]}) is False


def test_optimize_run_directory_covers_both_round0_and_repaired_cohorts(tmp_path: Path) -> None:
    dataset = tmp_path / "tasks.jsonl"
    tasks = [
        {
            "task_id": "t_round0",
            "prompt": "Return maximum subarray sum.",
            "hidden_tests": MAX_SUBARRAY_TESTS,
        },
        {
            "task_id": "t_repaired",
            "prompt": "Return maximum subarray sum.",
            "hidden_tests": MAX_SUBARRAY_TESTS,
        },
        {
            "task_id": "t_still_failing",
            "prompt": "Return maximum subarray sum.",
            "hidden_tests": MAX_SUBARRAY_TESTS,
        },
    ]
    dataset.write_text("".join(json.dumps(t) + "\n" for t in tasks), encoding="utf-8")

    run_dir = tmp_path / "run1"
    run_dir.mkdir()
    (run_dir / "generation_cache.json").write_text(
        json.dumps(
            {
                "entries": [
                    {"task_id": "t_round0", "code": QUADRATIC_MAX_SUBARRAY, "hidden": {"passed": True}},
                    {"task_id": "t_repaired", "code": "def max_subarray(nums): return 0\n", "hidden": {"passed": False}},
                    {"task_id": "t_still_failing", "code": "def max_subarray(nums): return 0\n", "hidden": {"passed": False}},
                ]
            }
        ),
        encoding="utf-8",
    )
    (run_dir / "programs.jsonl").write_text(
        json.dumps({"task_id": "t_repaired", "states": ["C", "PASS"]}) + "\n"
        + json.dumps({"task_id": "t_still_failing", "states": ["C", "C"]}) + "\n",
        encoding="utf-8",
    )
    (run_dir / "trajectories.jsonl").write_text(
        json.dumps({"task_id": "t_repaired", "iteration": 1, "code": QUADRATIC_MAX_SUBARRAY}) + "\n"
        + json.dumps({"task_id": "t_still_failing", "iteration": 1, "code": "def max_subarray(nums): return 1\n"}) + "\n",
        encoding="utf-8",
    )

    summary = optimize_run_directory(run_dir, dataset)
    assert summary["round0_verified"]["eligible_verified"] == 1
    assert summary["round0_verified"]["applied"] == 1
    assert summary["repaired_verified"]["eligible_verified"] == 1
    assert summary["repaired_verified"]["applied"] == 1
    assert summary["overall"]["applied"] == 2
    assert summary["overall"]["complexity_improved"] == 2
    assert (run_dir / "optimized_programs.jsonl").is_file()
    assert (run_dir / "optimization_summary.json").is_file()
