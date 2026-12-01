"""Optional, stricter verification layers for generated benchmark candidates.

These checks supplement (and never replace) the locked pytest oracle. Gates that
need task-specific semantic assumptions are opt-in via per-task verification
metadata; they are never guessed from type hints alone.
"""
from .pipeline import GateCheck, GateStatus, run_static_gates

__all__ = ["GateCheck", "GateStatus", "run_static_gates"]
