"""Resource-limit evaluation for the verifier's isolated pytest subprocess."""
from __future__ import annotations

from typing import Any


def check_resource_report(report: dict[str, Any], *, memory_limit_bytes: int) -> dict[str, Any]:
    """Classify measured tracemalloc peak and pytest completion state.

    Wall-clock enforcement is performed by ``ProjectVerifier`` while it owns
    the subprocess (and kills the process tree on timeout). Memory is measured
    by the pytest plugin only in strict-gate mode.
    """
    peak = report.get("resource_peak_bytes")
    if not isinstance(peak, int):
        return {"status": "unverified", "reason": "pytest did not report a tracemalloc peak"}
    if peak > memory_limit_bytes:
        return {"status": "fail", "peak_bytes": peak,
                "reason": f"peak {peak} bytes exceeds limit {memory_limit_bytes} bytes"}
    return {"status": "pass", "peak_bytes": peak}
