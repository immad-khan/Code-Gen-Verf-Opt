from __future__ import annotations

from tivr import web_gates


def _static_pass(*_args, **_kwargs):
    return {"status": "pass", "reason": "", "findings": []}


def test_web_request_path_executes_prompt_spec_probe_even_when_candidate_violates_contract(tmp_path, monkeypatch):
    source = '''def positive(n: int):
    """Raises ValueError if n is negative."""
    return n
'''
    (tmp_path / "solution.py").write_text(source, encoding="utf-8")
    monkeypatch.setattr(web_gates, "run_overfitting_gate", _static_pass)
    observed = {}

    def run_generated(_project, test_source, timeout_s=20.0):
        observed["source"] = test_source
        return {"status": "fail", "details": "AssertionError: expected ValueError"}

    monkeypatch.setattr(web_gates, "_run_generated_test", run_generated)
    report = web_gates.run_web_gates(str(tmp_path), "", "positive")
    assert report["specGap"]["status"] == "fail"
    assert "pytest.raises(ValueError)" in observed["source"]


def test_web_request_path_derives_explicit_metamorphic_property(tmp_path, monkeypatch):
    (tmp_path / "solution.py").write_text(
        "def square_each(values: list[int]):\n    return [value * value for value in values]\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(web_gates, "run_overfitting_gate", _static_pass)
    observed = {}

    def run_generated(_project, test_source, timeout_s=20.0):
        observed["source"] = test_source
        return {"status": "pass", "details": "1 passed"}

    monkeypatch.setattr(web_gates, "_run_generated_test", run_generated)
    report = web_gates.run_web_gates(
        str(tmp_path), "Square every number in the input list.", "square_each"
    )
    assert report["metamorphic"]["status"] == "pass"
    assert "left + right" in observed["source"]
    assert "solution.square_each(left + right)" in observed["source"]


def test_absent_specification_and_metamorphic_applicability_are_skips(tmp_path, monkeypatch):
    (tmp_path / "solution.py").write_text("def identity(value: int): return value\n", encoding="utf-8")
    monkeypatch.setattr(web_gates, "run_overfitting_gate", _static_pass)
    report = web_gates.run_web_gates(str(tmp_path), "", "identity")
    assert report["specGap"]["status"] == "skip"
    assert report["metamorphic"]["status"] == "skip"
