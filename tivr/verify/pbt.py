"""Task-specific Hypothesis test generation (no unsafe type-only assumptions)."""
from __future__ import annotations

from typing import Any

# A task opts in by declaring valid_inputs. Each mapping value selects a
# deliberately finite strategy. ``properties`` are additional named invariants.
_STRATEGIES = {
    "int": "st.integers()",
    "nonnegative_int": "st.integers(min_value=0)",
    "positive_int": "st.integers(min_value=1)",
    "text": "st.text(max_size=40)",
    "nonempty_text": "st.text(min_size=1, max_size=40)",
    "list_int": "st.lists(st.integers(), max_size=25)",
    "nonnegative_list_int": "st.lists(st.integers(min_value=0), max_size=25)",
}


def generate_pbt_tests(spec: dict[str, Any] | None) -> str | None:
    """Build a pytest module for a declared valid-input domain, else ``None``.

    Schema: ``{"function": "f", "valid_inputs": {"x": "int"},
    "properties": [{"kind": "idempotent"}]}``. The no-exception property is
    generated only when the task author explicitly declares the domain valid.
    """
    if not spec:
        return None
    function = spec.get("function")
    inputs = spec.get("valid_inputs")
    if not isinstance(function, str) or not function.isidentifier() or not isinstance(inputs, dict) or not inputs:
        return None
    if any(not isinstance(name, str) or not name.isidentifier()
           or not isinstance(kind, str) or kind not in _STRATEGIES
           for name, kind in inputs.items()):
        return None
    properties = spec.get("properties", [])
    if not isinstance(properties, list):
        return None
    arg_names = list(inputs)
    strategy_expr = ", ".join(f"{name}={_STRATEGIES[kind]}" for name, kind in inputs.items())
    call = f"{function}(" + ", ".join(arg_names) + ")"
    lines = ["import pytest", "from hypothesis import given, settings, strategies as st",
             f"from solution import {function}", "", "@settings(max_examples=100, deadline=None)",
             f"@given({strategy_expr})", "def test_hypothesis_no_exception(" + ", ".join(arg_names) + "):",
             f"    {call}"]
    for i, prop in enumerate(properties):
        if not isinstance(prop, dict):
            return None
        kind = prop.get("kind")
        if kind == "idempotent" and len(arg_names) == 1:
            arg = arg_names[0]
            lines += ["", "@settings(max_examples=100, deadline=None)",
                      f"@given({strategy_expr})", f"def test_hypothesis_idempotent_{i}({arg}):",
                      f"    once = {function}({arg})", f"    assert {function}(once) == once"]
        elif kind == "sum_add_zero" and len(arg_names) == 1 and inputs[arg_names[0]] in (
                "list_int", "nonnegative_list_int"):
            arg = arg_names[0]
            lines += ["", "@settings(max_examples=100, deadline=None)",
                      f"@given({strategy_expr})", f"def test_hypothesis_sum_add_zero_{i}({arg}):",
                      f"    assert {function}({arg}) == {function}({arg} + [0])"]
        elif kind == "commutative" and len(arg_names) == 2:
            a, b = arg_names
            lines += ["", "@settings(max_examples=100, deadline=None)",
                      f"@given({strategy_expr})", f"def test_hypothesis_commutative_{i}({a}, {b}):",
                      f"    assert {function}({a}, {b}) == {function}({b}, {a})"]
        else:
            # Unsupported properties must not be silently represented as passing.
            return None
    return "\n".join(lines) + "\n"
