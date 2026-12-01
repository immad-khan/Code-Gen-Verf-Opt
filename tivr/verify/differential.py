"""Private-oracle Hypothesis differential testing for benchmark function tasks.

The reference implementation runs in a private oracle worker launched by the
verifier. Candidate code runs in a separate worker that receives only generated
inputs, never the oracle source or expected outputs. This is important for keeping
benchmark references out of the candidate project directory.
"""
from __future__ import annotations

import ast
import copy
import json
import math
import os
import queue
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

from hypothesis import HealthCheck, given, settings, strategies as st
from hypothesis.errors import Unsatisfiable

from tivr.equivalence import Unserializable, equivalent, from_source, to_source


def _restore_example(value: Any) -> Any:
    """Restore tuple/set-like task input markers written by the task exporter."""
    if isinstance(value, list):
        return [_restore_example(item) for item in value]
    if isinstance(value, dict):
        if set(value) == {"__tivr_complex__"}:
            return complex(*value["__tivr_complex__"])
        if set(value) == {"__tivr_bytes__"}:
            return bytes.fromhex(value["__tivr_bytes__"])
        if set(value) == {"__tivr_tuple__"}:
            return tuple(_restore_example(item) for item in value["__tivr_tuple__"])
        if set(value) == {"__tivr_set__"}:
            return set(_restore_example(item) for item in value["__tivr_set__"])
        if set(value) == {"__tivr_frozenset__"}:
            return frozenset(_restore_example(item) for item in value["__tivr_frozenset__"])
        if set(value) == {"__tivr_dict__"}:
            return {_restore_example(k): _restore_example(v) for k, v in value["__tivr_dict__"]}
        return {key: _restore_example(item) for key, item in value.items()}
    return value


def _example_strategy(values: list[Any]) -> str:
    """Infer a bounded strategy from trusted benchmark input examples."""
    values = [v for v in values if v is not None]
    if not values:
        return ""
    kind = type(values[0])
    if any(type(value) is not kind for value in values):
        groups: dict[type, list[Any]] = {}
        for value in values:
            groups.setdefault(type(value), []).append(value)
        parts = [_example_strategy(group) for group in groups.values()]
        return "st.one_of(" + ", ".join(parts) + ")" if all(parts) else ""
    if kind is bool:
        return "st.booleans()"
    if kind is int:
        low, high = min(values), max(values)
        anchor = min(values, key=abs)
        local_low, local_high = max(low, anchor - 1000), min(high, anchor + 1000)
        nearby = [value for value in values if local_low <= value <= local_high]
        bounded = f"st.integers(min_value={local_low}, max_value={local_high})"
        return (f"st.one_of(st.sampled_from({nearby!r}), {bounded})"
                if nearby else bounded)
    if kind is float:
        finite = [value for value in values if value == value and abs(value) != float("inf")]
        if not finite:
            return f"st.sampled_from({values!r})"
        low, high = min(finite), max(finite)
        anchor = min(finite, key=abs)
        local_low, local_high = max(low, anchor - 1000.0), min(high, anchor + 1000.0)
        nearby = [value for value in finite if local_low <= value <= local_high]
        bounded = (f"st.floats(min_value={local_low!r}, max_value={local_high!r}, "
                   "allow_nan=False, allow_infinity=False)")
        return (f"st.one_of(st.sampled_from({nearby!r}), {bounded})"
                if nearby else bounded)
    if kind is complex:
        return "st.complex_numbers(allow_nan=False, allow_infinity=False)"
    if kind is str:
        tokens = sorted({token for value in values for token in value.split()})
        sampled = f"st.sampled_from({values!r})"
        if not tokens:
            return sampled
        # Mutate only the vocabulary visible in task-supplied examples, avoiding
        # arbitrary Unicode strings that are overwhelmingly outside task domains.
        words = (f"st.lists(st.sampled_from({tokens!r}), max_size=6)"
                 ".map(lambda parts: ' '.join(parts))")
        return f"st.one_of({sampled}, {words})"
    if kind is list:
        elements = [item for value in values for item in value]
        child = _example_strategy(elements) if elements else "st.integers(min_value=-1000, max_value=1000)"
        return f"st.lists({child}, max_size=6)" if child else ""
    if kind is tuple:
        elements = [item for value in values for item in value]
        child = _example_strategy(elements) if elements else "st.integers()"
        return f"st.lists({child}, max_size=6).map(tuple)" if child else ""
    if kind in (set, frozenset):
        elements = [item for value in values for item in value]
        child = _example_strategy(elements) if elements else "st.integers()"
        expression = f"st.sets({child}, max_size=6)" if child else ""
        return expression + ".map(frozenset)" if expression and kind is frozenset else expression
    if kind is dict:
        pairs = [(k, v) for value in values for k, v in value.items()]
        if not pairs:
            return "st.dictionaries(st.text(max_size=10), st.integers(), max_size=6)"
        key = _example_strategy([p[0] for p in pairs])
        value = _example_strategy([p[1] for p in pairs])
        return f"st.dictionaries({key}, {value}, max_size=6)" if key and value else ""
    return ""


def _same_observed_output(actual: Any, expected: Any) -> bool:
    """Exact recursive fallback for identical non-finite reference outputs.

    The shared benchmark comparator intentionally rejects NaN. Differential
    testing needs one extra case: when both isolated runs produce NaN in the
    same position, that is not evidence that identical code differs.
    """
    if isinstance(actual, float) and isinstance(expected, float):
        if math.isnan(actual) and math.isnan(expected):
            return True
        return actual == expected
    if type(actual) is not type(expected):
        return False
    if isinstance(actual, (list, tuple)):
        return len(actual) == len(expected) and all(
            _same_observed_output(a, e) for a, e in zip(actual, expected))
    if isinstance(actual, dict):
        return (actual.keys() == expected.keys()
                and all(_same_observed_output(actual[key], expected[key]) for key in actual))
    try:
        return bool(actual == expected)
    except Exception:
        return False


_CANDIDATE_WORKER = r'''import contextlib, importlib, io, json, os, resource, sys
candidate_dir, repo_root = sys.argv[2], sys.argv[3]
memory_limit = int(sys.argv[4])
sys.path = [entry for entry in sys.path
            if os.path.abspath(entry or os.getcwd()) != os.path.abspath(candidate_dir)]
sys.path.insert(0, repo_root)
from tivr.equivalence import from_source, to_source
sys.path.insert(0, candidate_dir)
module = importlib.import_module("solution")
function = getattr(module, sys.argv[1])
for line in sys.stdin:
    request = json.loads(line)
    args = from_source(request["args"])
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            result = function(*args)
        response = {"value": to_source(result)}
    except BaseException as exc:
        response = {"error": type(exc).__name__ + ": " + str(exc)[:200]}
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else peak * 1024
    if peak_bytes > memory_limit:
        response = {"error": f"MemoryError: process RSS peak {peak_bytes} exceeded {memory_limit}"}
    else:
        response["memory_peak_bytes"] = peak_bytes
    sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
    sys.stdout.flush()
'''


_REFERENCE_WORKER = r'''import contextlib, io, json, sys
from tivr.equivalence import from_source, to_source
request = json.loads(sys.stdin.readline())
namespace = {"__name__": "_tivr_reference"}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(request["source"], "<trusted-reference>", "exec"), namespace)
    function = namespace[request["function"]]
except BaseException as exc:
    print(json.dumps({"worker_error": type(exc).__name__ + ": " + str(exc)[:200]}), flush=True)
    raise SystemExit(1)
print(json.dumps({"ready": True}), flush=True)
for line in sys.stdin:
    request = json.loads(line)
    args = from_source(request["args"])
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            result = function(*args)
        response = {"value": to_source(result)}
    except BaseException as exc:
        response = {"exception": type(exc).__name__ + ": " + str(exc)[:200]}
    print(json.dumps(response, ensure_ascii=False), flush=True)
'''


class _ReferenceWorker:
    """Trusted oracle process, isolated from the candidate worker and files."""

    def __init__(self, source: str, function: str, python: str, timeout_s: float):
        self.timeout_s = timeout_s
        self.last_call_duration = 0.0
        self.messages: queue.Queue[str | None] = queue.Queue()
        repo_root = str(Path(__file__).resolve().parents[2])
        env = dict(os.environ)
        env["PYTHONPATH"] = os.pathsep.join([repo_root, env.get("PYTHONPATH", "")])
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONHASHSEED"] = "0"
        self.proc = subprocess.Popen(
            [python, "-c", _REFERENCE_WORKER], cwd=repo_root, env=env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, bufsize=1)
        threading.Thread(target=self._read_output, daemon=True).start()
        assert self.proc.stdin is not None
        self.proc.stdin.write(json.dumps({"source": source, "function": function}) + "\n")
        self.proc.stdin.flush()
        response = self._receive(5.0)
        if not response or not response.get("ready"):
            self.close()
            detail = response.get("worker_error") if response else "no response"
            raise RuntimeError(f"trusted reference process failed to initialize: {detail}")

    def _read_output(self) -> None:
        assert self.proc.stdout is not None
        for line in self.proc.stdout:
            self.messages.put(line)
        self.messages.put(None)

    def _receive(self, timeout: float) -> dict[str, Any] | None:
        try:
            line = self.messages.get(timeout=timeout)
        except queue.Empty:
            return None
        if line is None:
            return None
        try:
            row = json.loads(line)
            return row if isinstance(row, dict) else None
        except json.JSONDecodeError:
            return None

    def call(self, args: tuple[Any, ...]) -> tuple[str, Any]:
        call_started = time.monotonic()
        self.last_call_duration = 0.0
        try:
            request = {"args": to_source(args)}
            assert self.proc.stdin is not None
            self.proc.stdin.write(json.dumps(request, ensure_ascii=False) + "\n")
            self.proc.stdin.flush()
        except (OSError, Unserializable) as exc:
            return "unverified", str(exc)
        response = self._receive(self.timeout_s)
        self.last_call_duration = time.monotonic() - call_started
        if response is None:
            self.close()
            return "timeout", f"trusted reference exceeded {self.timeout_s}s"
        if "exception" in response:
            return "invalid", response["exception"]
        if "value" not in response:
            return "unverified", str(response.get("worker_error") or "invalid reference response")
        try:
            return "ok", from_source(response["value"])
        except Exception as exc:
            return "unverified", f"could not decode reference output: {exc}"

    def close(self) -> None:
        if self.proc.poll() is None:
            self.proc.kill()
        try:
            self.proc.communicate(timeout=1)
        except Exception:
            pass


def run_differential_gate(spec: dict[str, Any] | None, candidate_dir: str | os.PathLike[str], *,
                          python: str = sys.executable, timeout_s: float = 45.0,
                          reference_timeout_s: float = 2.0,
                          gate_timeout_s: float = 60.0,
                          memory_limit_bytes: int = 512 * 1024 * 1024,
                          max_examples: int = 100) -> dict[str, Any]:
    """Return pass/fail/unverified for reference-vs-candidate generated inputs.

    This is limited to callable, deterministic function tasks with serializable
    arguments/results. Reference exceptions filter invalid-domain inputs; a
    candidate exception where the reference returns is a failure. At least ten
    generated valid inputs (in addition to forced benchmark examples) are
    required to call the layer verified.
    """
    gate_started = time.monotonic()
    if not isinstance(gate_timeout_s, (int, float)) or not 0 < gate_timeout_s < float("inf"):
        return {"status": "unverified", "reason": "invalid differential gate deadline"}
    if (isinstance(memory_limit_bytes, bool) or not isinstance(memory_limit_bytes, int)
            or memory_limit_bytes <= 0):
        return {"status": "unverified", "reason": "invalid differential memory limit"}
    if not isinstance(spec, dict):
        return {"status": "unverified", "reason": "missing differential specification"}
    function = spec.get("function")
    reference_source = spec.get("reference_source")
    examples = spec.get("argument_examples", [])
    if (not isinstance(function, str) or not function.isidentifier()
            or not isinstance(reference_source, str) or not reference_source.strip()
            or not isinstance(examples, list)):
        return {"status": "unverified", "reason": "malformed differential specification"}
    try:
        tree = ast.parse(reference_source)
        ref_fn = next((node for node in ast.walk(tree)
                       if isinstance(node, ast.FunctionDef) and node.name == function), None)
        if ref_fn is None or ref_fn.args.kwonlyargs or ref_fn.args.vararg or ref_fn.args.kwarg:
            return {"status": "unverified", "reason": "reference function/signature is unsupported"}
    except Exception as exc:
        return {"status": "unverified", "reason": f"reference could not be parsed: {type(exc).__name__}: {exc}"}

    parameters = [*ref_fn.args.posonlyargs, *ref_fn.args.args]
    if not parameters:
        return {"status": "unverified", "reason": "zero-argument differential tasks are unsupported"}
    restored_examples = []
    for example in examples:
        try:
            restored = _restore_example(example)
            if isinstance(restored, (list, tuple)) and len(restored) == len(parameters):
                restored_examples.append(tuple(restored))
        except (TypeError, ValueError):
            continue
    examples = restored_examples[:16]
    strategies = []
    defaults = [None] * (len(parameters) - len(ref_fn.args.defaults)) + list(ref_fn.args.defaults)
    for i, parameter in enumerate(parameters):
        # Shape randomization from task-supplied trusted examples, not hints alone.
        # Type annotations do not establish the semantic input domain.
        expr = _example_strategy([case[i] for case in examples])
        if not expr:
            try:
                default = ast.literal_eval(defaults[i]) if defaults[i] is not None else None
            except (ValueError, TypeError):
                default = None
            if default is not None:
                expr = f"st.just({default!r})"
        if not expr:
            return {"status": "unverified", "reason": f"cannot infer a valid strategy for argument {parameter.arg!r}"}
        try:
            strategies.append(eval(expr, {"st": st}, {}))
        except Exception as exc:
            return {"status": "unverified", "reason": f"invalid generated strategy: {exc}"}

    atol = spec.get("atol", 0)
    try:
        atol = float(atol)
        if atol < 0 or atol != atol or atol == float("inf"):
            raise ValueError("atol must be finite and nonnegative")
    except (TypeError, ValueError) as exc:
        return {"status": "unverified", "reason": f"invalid comparison tolerance: {exc}"}

    cases: list[tuple[tuple[Any, ...], Any]] = []
    try:
        oracle = _ReferenceWorker(reference_source, function, python, reference_timeout_s)
    except Exception as exc:
        return {"status": "unverified", "reason": f"reference worker could not start: {exc}"}

    example_call_durations: list[float] = []

    def add_case(args: tuple[Any, ...]) -> tuple[str, str]:
        status, value = oracle.call(args)
        example_call_durations.append(oracle.last_call_duration)
        if status == "ok":
            cases.append((copy.deepcopy(args), copy.deepcopy(value)))
        return status, str(value) if status != "ok" else ""

    for example_args in examples:
        if gate_timeout_s - (time.monotonic() - gate_started) <= 0:
            oracle.close()
            return {"status": "unverified", "reason": f"differential gate exceeded {gate_timeout_s}s"}
        status, reason = add_case(example_args)
        if status in ("timeout", "unverified"):
            oracle.close()
            return {"status": "unverified", "reason": reason or "reference example could not be verified"}

    generated_inputs: list[tuple[Any, ...]] = []

    @settings(max_examples=max_examples * 2, deadline=None, derandomize=True, database=None,
              suppress_health_check=[HealthCheck.filter_too_much, HealthCheck.too_slow])
    @given(_tivr_args=st.tuples(*strategies))
    def collect(_tivr_args: tuple[Any, ...]) -> None:
        # Keep the Hypothesis property pure: references may be nondeterministic,
        # stateful, slow, or reject inputs, so call each generated input once later.
        generated_inputs.append(tuple(_tivr_args))

    generation_error = None
    try:
        collect()
    except Unsatisfiable:
        pass
    except Exception as exc:
        generation_error = f"Hypothesis generation failed: {type(exc).__name__}: {exc}"
    if generation_error:
        oracle.close()
        return {"status": "unverified", "reason": generation_error}

    observed_mean = (sum(example_call_durations) / len(example_call_durations)
                    if example_call_durations else 0.0)
    # Match test volume to oracle cost. Expensive reference tasks retain at least
    # ten new probes without letting 100 large cases turn canonical code into a
    # timeout false positive. This is a budget heuristic, not a correctness proof.
    effective_examples = max(10, min(max_examples, int(5.0 / max(observed_mean, 0.05))))
    generated = 0
    for args in generated_inputs:
        remaining = gate_timeout_s - (time.monotonic() - gate_started)
        if remaining <= 0:
            oracle.close()
            return {"status": "unverified", "reason": f"differential gate exceeded {gate_timeout_s}s"}
        status, expected = oracle.call(args)
        if status == "invalid":
            continue
        if status != "ok":
            oracle.close()
            return {"status": "unverified", "reason": str(expected) or "reference call could not be verified"}
        cases.append((copy.deepcopy(args), copy.deepcopy(expected)))
        generated += 1
        if generated >= effective_examples:
            break
    oracle.close()
    if generated < 10:
        return {"status": "unverified", "reason": f"only {generated} valid generated cases were available",
                "examples": len(examples)}

    requests = []
    for args, _ in cases:
        try:
            requests.append(json.dumps({"args": to_source(args)}, ensure_ascii=False) + "\n")
        except Unserializable as exc:
            return {"status": "unverified", "reason": f"input serialization failed: {exc}"}
    env = dict(os.environ)
    repo_root = str(Path(__file__).resolve().parents[2])
    project = str(Path(candidate_dir).resolve())
    env["PYTHONPATH"] = os.pathsep.join([repo_root, env.get("PYTHONPATH", "")])
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONHASHSEED"] = "0"
    remaining = gate_timeout_s - (time.monotonic() - gate_started)
    if remaining <= 0:
        return {"status": "unverified", "reason": f"differential gate exceeded {gate_timeout_s}s"}
    candidate_timeout = min(timeout_s, remaining)
    try:
        proc = subprocess.run([python, "-c", _CANDIDATE_WORKER, function, project, repo_root,
                               str(memory_limit_bytes)],
                              cwd=project, env=env, input="".join(requests),
                              capture_output=True, text=True, timeout=candidate_timeout, check=False)
    except subprocess.TimeoutExpired:
        return {"status": "fail", "reason": f"candidate differential worker exceeded {candidate_timeout:.2f}s",
                "examples": len(cases)}
    except OSError as exc:
        return {"status": "unverified", "reason": f"candidate worker could not start: {exc}"}
    rows = proc.stdout.splitlines()
    if proc.returncode != 0 or len(rows) != len(cases):
        detail = (proc.stderr or proc.stdout).strip().splitlines()
        return {"status": "fail", "reason": "candidate differential worker crashed or returned malformed output" +
                (f": {detail[-1][:200]}" if detail else ""), "examples": len(cases)}
    failures = []
    for i, (row, (args, expected)) in enumerate(zip(rows, cases)):
        try:
            result = json.loads(row)
            if "error" in result:
                failures.append(f"case {i}: candidate raised {result['error']} for args={args!r}"[:300])
                continue
            actual = from_source(result["value"])
            if not equivalent(actual, expected, atol) and not _same_observed_output(actual, expected):
                failures.append(f"case {i}: candidate/reference outputs differ for args={args!r}"[:300])
        except Exception as exc:
            failures.append(f"case {i}: invalid worker response ({type(exc).__name__})")
    return {"status": "fail" if failures else "pass", "examples": len(cases),
            "generated_examples": generated, "target_generated_examples": effective_examples,
            "failures": failures[:5]}
