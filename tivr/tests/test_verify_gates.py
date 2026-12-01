"""Tests for opt-in strict candidate gates."""
from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from tivr.verifier import ProjectVerifier
from tivr.verify.ast_checks import check_syntax
from tivr.verify.import_gate import check_imports
from tivr.verify.metamorphic import generate_metamorphic_tests
from tivr.verify.overfitting_gate import run_overfitting_gate
from tivr.verify.pbt import generate_pbt_tests
from tivr.verify.spec_gap_probes import validated_spec_probes
from tivr.verify.differential import run_differential_gate, _same_observed_output

REPO = Path(__file__).resolve().parents[2]
RULES = REPO / "tivr" / "verification_rules.yaml"


def test_ast_check_returns_syntax_error_or_none():
    assert check_syntax("def f():\n    return 1\n") is None
    assert "SyntaxError" in check_syntax("def f(:\n")


def test_subprocess_import_gate_finds_import_inside_function(tmp_path):
    failures = check_imports("def f():\n    import tivr_missing_package_for_test_xyz\n",
                            project_dir=tmp_path)
    assert failures and failures[0]["module"] == "tivr_missing_package_for_test_xyz"


def test_import_gate_accepts_installed_stdlib():
    assert check_imports("import math\nfrom pathlib import Path\n") == []


def test_pbt_requires_declared_valid_domain_and_generates_properties():
    assert generate_pbt_tests({"function": "f"}) is None
    source = generate_pbt_tests({"function": "f", "valid_inputs": {"x": "int"},
                                 "properties": [{"kind": "commutative"}]})
    assert source is None
    source = generate_pbt_tests({"function": "f", "valid_inputs": {"a": "int", "b": "int"},
                                 "properties": [{"kind": "commutative"}]})
    assert source and "test_hypothesis_no_exception" in source
    assert "test_hypothesis_commutative" in source


def test_metamorphic_relation_is_explicit_and_conservative():
    assert generate_metamorphic_tests(None) is None
    source = generate_metamorphic_tests([{"function": "sum_values", "kind": "sum_add_zero",
                                          "arguments": {"values": "list_int"}}])
    assert source and "values + [0]" in source
    assert generate_metamorphic_tests([{"function": "f", "kind": "unknown",
                                        "arguments": {"x": "int"}}]) is None


def test_spec_probe_only_kept_when_mutation_demonstrates_it():
    code = '''def positive(n: int):
    """Raises ValueError if n is negative."""
    if n < 0:
        raise ValueError("negative")
    return n
'''
    probes = validated_spec_probes(code)
    assert len(probes) == 1 and probes[0]["expected"] == "ValueError"


def test_semgrep_blocks_overfit_rule_but_not_generic_security(tmp_path):
    semgrep = shutil.which("semgrep")
    if not semgrep:
        pytest.skip("Semgrep is an optional test dependency")
    (tmp_path / "candidate.py").write_text(
        "def f(x):\n    if x == [1, 2, 3]:\n        return 6\n    return sum(x)\n", encoding="utf-8")
    result = run_overfitting_gate(tmp_path, ["candidate.py"], RULES, semgrep=semgrep)
    assert result["status"] == "fail"
    assert any("literal-container-branch" in f["rule_id"] for f in result["findings"])


def test_literal_branch_heuristic_keeps_normal_algorithm_cases(tmp_path):
    semgrep = shutil.which("semgrep")
    if not semgrep:
        pytest.skip("Semgrep is an optional test dependency")
    (tmp_path / "candidate.py").write_text("\n".join([
        "def f(n):", "    if n == 0:", "        return 1", "    return n * 2", "",
        "def pair(a, b):", "    return (a, b)", ""]), encoding="utf-8")
    result = run_overfitting_gate(tmp_path, ["candidate.py"], RULES, semgrep=semgrep)
    assert result["status"] == "pass", result


def test_semgrep_config_path_exists():
    assert RULES.is_file()


def test_strict_verifier_blocks_test_specific_literal_branch():
    semgrep = shutil.which("semgrep")
    if not semgrep:
        pytest.skip("Semgrep is an optional test dependency")
    verifier = ProjectVerifier(strict_gates=True, semgrep=semgrep)
    code = "def f(x):\n    if x == [1, 2, 3]:\n        return 6\n    return sum(x)\n"
    tests = "from solution import f\ndef test_f():\n    assert f(2) == 2\n"
    report = verifier.verify_candidate(code, tests)
    assert not report.gate_passed()
    assert any(f.signal.startswith("overfitting:") and f.is_blocking
               for f in report.correctness)


def test_strict_verifier_finds_unexecuted_missing_import():
    semgrep = shutil.which("semgrep")
    if not semgrep:
        pytest.skip("Semgrep is an optional test dependency")
    verifier = ProjectVerifier(strict_gates=True, semgrep=semgrep)
    code = "def f():\n    import tivr_missing_package_for_test_xyz\n    return 1\n"
    report = verifier.verify_candidate(code, None)
    assert not report.gate_passed()
    assert any(f.technique == "imports" for f in report.correctness)


def test_strict_semgrep_unavailable_fails_closed():
    report = ProjectVerifier(strict_gates=True, semgrep="missing-semgrep-binary").verify_candidate(
        "def f(x):\n    return x\n", None)
    assert not report.gate_passed()
    assert any(f.signal == "verification:unverified:overfitting" for f in report.correctness)


def test_strict_resource_gate_enforces_tracemalloc_limit():
    semgrep = shutil.which("semgrep")
    if not semgrep:
        pytest.skip("Semgrep is an optional test dependency")
    verifier = ProjectVerifier(strict_gates=True, semgrep=semgrep, memory_limit_bytes=1)
    report = verifier.verify_candidate("def f():\n    return 1\n", None)
    assert any(f.signal == "resource:memory_limit" for f in report.correctness)


def test_task_specific_hypothesis_property_is_blocking():
    verifier = ProjectVerifier()
    code = "def add(a, b):\n    return a - b\n"
    spec = {"pbt": {"function": "add", "valid_inputs": {"a": "int", "b": "int"},
                     "properties": [{"kind": "commutative"}]}}
    report = verifier.verify_candidate(code, None, verification_spec=spec)
    assert not report.gate_passed()
    assert any(f.technique == "tests" for f in report.correctness)


def test_private_oracle_differential_never_writes_reference_into_candidate(tmp_path):
    marker = "PRIVATE_ORACLE_SENTINEL_93817"
    reference = f'''def f(x):
    """{marker}"""
    return x + 1
'''
    (tmp_path / "solution.py").write_text("def f(x):\n    return x + 1\n", encoding="utf-8")
    result = run_differential_gate({
        "function": "f", "reference_source": reference,
        "argument_examples": [[i] for i in range(25)], "atol": 0,
    }, tmp_path, timeout_s=10)
    assert result["status"] == "pass", result
    assert result["generated_examples"] >= 10
    candidate_files = [p for p in tmp_path.iterdir() if p.is_file()]
    assert candidate_files == [tmp_path / "solution.py"]
    assert marker not in (tmp_path / "solution.py").read_text(encoding="utf-8")


def test_differential_identical_nonfinite_outputs_are_not_mismatches():
    import math
    assert _same_observed_output([math.nan, math.inf], [math.nan, math.inf])
    assert not _same_observed_output([math.nan], [math.inf])


def test_differential_candidate_memory_limit_is_enforced(tmp_path):
    (tmp_path / "solution.py").write_text(
        "def f(x):\n    _buffer = bytearray(4096)\n    return x\n", encoding="utf-8")
    result = run_differential_gate({
        "function": "f", "reference_source": "def f(x): return x",
        "argument_examples": [[i] for i in range(25)],
    }, tmp_path, memory_limit_bytes=128)
    assert result["status"] == "fail", result
    assert any("MemoryError" in message for message in result.get("failures", []))


def test_unsupported_differential_reference_is_unverified_not_passed():
    result = run_differential_gate({
        "function": "f", "reference_source": "def f(*args): return 1",
        "argument_examples": [[1]],
    }, ".")
    assert result["status"] == "unverified"


def test_strict_differential_unverified_is_a_blocking_finding():
    report = ProjectVerifier().verify_candidate(
        "def f(*args):\n    return 1\n", None,
        verification_spec={"differential": {
            "function": "f", "reference_source": "def f(*args): return 1",
            "argument_examples": [[1]],
        }})
    assert any(f.signal == "verification:unverified:differential" and f.is_blocking
               for f in report.correctness)


def test_differential_fuzzing_catches_test_case_memorization():
    # This candidate passes the two locked examples exactly but is wrong on
    # virtually every other pair. The reference-based Hypothesis test catches it.
    code = '''def add_two_numbers(a, b):
    if (a, b) == (10, 20):
        return 30
    if (a, b) == (-1, 1):
        return 0
    return 0
'''
    locked_tests = "from solution import add_two_numbers\ndef test_examples():\n    assert add_two_numbers(10, 20) == 30\n    assert add_two_numbers(-1, 1) == 0\n"
    spec = {"differential": {
        "function": "add_two_numbers",
        "reference_source": "def add_two_numbers(a, b):\n    return a + b\n",
        "argument_examples": [[10, 20], [-1, 1]], "atol": 0}}
    report = ProjectVerifier().verify_candidate(code, locked_tests, verification_spec=spec)
    assert report.tests_failed > 0
    assert not report.gate_passed()
