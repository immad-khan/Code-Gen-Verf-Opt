"""Generate pytest checks for explicitly declared metamorphic relations."""
from __future__ import annotations

from typing import Any

_STRATEGIES = {
    "int": "st.integers()",
    "nonnegative_int": "st.integers(min_value=0)",
    "text": "st.text(max_size=40)",
    "list_int": "st.lists(st.integers(), max_size=25)",
}


def generate_metamorphic_tests(spec: list[dict[str, Any]] | None) -> str | None:
    """Build task-authored relation tests, or return ``None`` when not declared.

    Relations: ``sum_add_zero`` / ``permutation_invariant`` on a list,
    ``reverse_involution`` on a list or string, and ``commutative`` on two args.
    Arguments map names to an explicit strategy name, avoiding guesses about
    valid inputs from annotations alone.
    """
    if not spec:
        return None
    lines = ["from hypothesis import given, settings, strategies as st",
             "import solution", ""]
    for i, rel in enumerate(spec):
        if not isinstance(rel, dict):
            return None
        fn, args, kind = rel.get("function"), rel.get("arguments"), rel.get("kind")
        if not isinstance(fn, str) or not fn.isidentifier() or not isinstance(args, dict) or not args:
            return None
        if any(not isinstance(n, str) or not n.isidentifier()
               or not isinstance(strategy, str) or strategy not in _STRATEGIES
               for n, strategy in args.items()):
            return None
        names = list(args)
        decorator = ", ".join(f"{n}={_STRATEGIES[t]}" for n, t in args.items())
        if kind == "permutation_invariant" and len(names) == 1 and args[names[0]] == "list_int":
            x = names[0]
            lines += ["@settings(max_examples=100, deadline=None)",
                      f"@given({decorator}, data=st.data())", f"def test_mr_{i}({x}, data):",
                      f"    shuffled = list(data.draw(st.permutations({x})))",
                      f"    assert solution.{fn}({x}) == solution.{fn}(shuffled)", ""]
        elif kind == "sum_add_zero" and len(names) == 1 and args[names[0]] == "list_int":
            x = names[0]
            lines += ["@settings(max_examples=100, deadline=None)", f"@given({decorator})",
                      f"def test_mr_{i}({x}):",
                      f"    assert solution.{fn}({x}) == solution.{fn}({x} + [0])", ""]
        elif kind == "reverse_involution" and len(names) == 1 and args[names[0]] in ("list_int", "text"):
            x = names[0]
            lines += ["@settings(max_examples=100, deadline=None)", f"@given({decorator})",
                      f"def test_mr_{i}({x}):", f"    assert solution.{fn}(solution.{fn}({x})) == {x}", ""]
        elif kind == "commutative" and len(names) == 2:
            a, b = names
            lines += ["@settings(max_examples=100, deadline=None)", f"@given({decorator})",
                      f"def test_mr_{i}({a}, {b}):", f"    assert solution.{fn}({a}, {b}) == solution.{fn}({b}, {a})", ""]
        elif kind == "list_concatenation_homomorphism" and len(names) == 1 and args[names[0]] == "list_int":
            x = names[0]
            lines += ["@settings(max_examples=100, deadline=None)",
                      f"@given(left={_STRATEGIES['list_int']}, right={_STRATEGIES['list_int']})",
                      f"def test_mr_{i}(left, right):",
                      f"    assert solution.{fn}(left + right) == solution.{fn}(left) + solution.{fn}(right)", ""]
        else:
            return None
    return "\n".join(lines) + "\n"
