"""
independent_checks.py — Independent Checks Engine
Runs two advisory checks (warnings only; never changes verdict or locked tests):
1. Prompt examples: extracts examples from user prompt, runs them as extra tests labeled "from prompt".
2. Fuzz check: Hypothesis testing derived from signature type hints. Flags unexpected exceptions,
   wrong return types, and timeouts. Shows count of inputs tried.
"""
from __future__ import annotations
import ast
import json
import os
import re
import sys
import time
from typing import Any, Dict, List, Optional, Tuple

try:
    import hypothesis
    from hypothesis import given, settings, strategies as st
    HAS_HYPOTHESIS = True
except ImportError:
    HAS_HYPOTHESIS = False


# ─────────────────────────────────────────────────────────────────────────────
# 1. Prompt Examples Extraction & Evaluation
# ─────────────────────────────────────────────────────────────────────────────

def extract_prompt_examples(prompt: str, func_name: str) -> List[Dict[str, str]]:
    """
    Extracts (call_str, expected_str) examples from the prompt text.
    Handles doctests, 'Input: ... Output: ...', and 'func(...) == ...' patterns.
    """
    examples: List[Dict[str, str]] = []
    if not prompt or not func_name:
        return examples

    # 1. Doctest pattern: >>> func(args) \n expected
    doctest_pattern = re.compile(
        rf">>>\s*({re.escape(func_name)}\s*\([^)]*\))\s*\n\s*([^\n>]+)",
        re.MULTILINE
    )
    for m in doctest_pattern.finditer(prompt):
        call_expr = m.group(1).strip()
        expected = m.group(2).strip()
        examples.append({
            "example": f"{call_expr} -> {expected}",
            "input": call_expr,
            "expected": expected
        })

    # 2. Leetcode / Markdown pattern:
    # Example ...: Input: ... Output: ...
    ex_block_pattern = re.compile(
        r"(?:Example\s*\d*:?|Sample Input:?)\s*(?:Input|args):\s*([^\n]+)\s*\n\s*(?:Output|result|returns?):\s*([^\n]+)",
        re.IGNORECASE | re.MULTILINE
    )
    for m in ex_block_pattern.finditer(prompt):
        raw_in = m.group(1).strip()
        raw_out = m.group(2).strip()
        # Build call: func_name(raw_in) if not already function call
        call_expr = raw_in if raw_in.startswith(f"{func_name}(") else f"{func_name}({raw_in})"
        examples.append({
            "example": f"{call_expr} -> {raw_out}",
            "input": call_expr,
            "expected": raw_out
        })

    # 3. Direct equality / arrow pattern: func(args) == expected or func(args) -> expected
    eq_pattern = re.compile(
        rf"({re.escape(func_name)}\s*\([^)]*\))\s*(?:==|->)\s*([^\n;]+)",
        re.MULTILINE
    )
    for m in eq_pattern.finditer(prompt):
        call_expr = m.group(1).strip()
        expected = m.group(2).strip()
        # Avoid signatures like func(a: int) -> int
        if ":" in call_expr or "def " in call_expr:
            continue
        try:
            parsed = ast.parse(call_expr)
            if not any(isinstance(n, ast.Call) for n in ast.walk(parsed)):
                continue
        except Exception:
            continue

        if not any(e["input"] == call_expr for e in examples):
            examples.append({
                "example": f"{call_expr} == {expected}",
                "input": call_expr,
                "expected": expected
            })

    return examples


def run_prompt_examples(func_obj: Any, examples: List[Dict[str, str]]) -> Dict[str, Any]:
    """Runs extracted prompt examples against the function object."""
    results: List[Dict[str, Any]] = []
    warnings: List[str] = []
    passed_count = 0
    failed_count = 0

    for ex in examples:
        call_str = ex["input"]
        expected_str = ex["expected"]
        item: Dict[str, Any] = {
            "example": ex["example"],
            "input": call_str,
            "expected": expected_str,
            "actual": "",
            "passed": False,
            "error": None
        }

        try:
            # Safely evaluate function call in environment where func_obj is available
            eval_env = {func_obj.__name__: func_obj}
            actual_val = eval(call_str, {"__builtins__": __builtins__}, eval_env)
            item["actual"] = repr(actual_val)

            # Parse expected value
            try:
                expected_val = eval(expected_str, {"__builtins__": __builtins__}, {})
                matches = (actual_val == expected_val)
            except Exception:
                matches = (str(actual_val).strip() == expected_str.strip() or
                           repr(actual_val).strip() == expected_str.strip())

            if matches:
                item["passed"] = True
                passed_count += 1
            else:
                item["passed"] = False
                failed_count += 1
                warnings.append(
                    f"[from prompt] Example mismatch: '{call_str}' produced {item['actual']}, expected {expected_str}"
                )
        except Exception as e:
            item["passed"] = False
            item["error"] = f"{type(e).__name__}: {e}"
            item["actual"] = f"<Raised {type(e).__name__}>"
            failed_count += 1
            warnings.append(
                f"[from prompt] Example execution failed for '{call_str}': {type(e).__name__}: {e}"
            )

        results.append(item)

    return {
        "executed": len(examples) > 0,
        "totalExamples": len(examples),
        "passedExamples": passed_count,
        "failedExamples": failed_count,
        "examples": results,
        "warnings": warnings
    }


# ─────────────────────────────────────────────────────────────────────────────
# 2. Fuzz Check via Hypothesis
# ─────────────────────────────────────────────────────────────────────────────

def get_strategy_for_type(type_hint: str) -> Optional[Any]:
    """Maps a Python type hint string to a Hypothesis strategy. Returns None if unsupported."""
    if not HAS_HYPOTHESIS:
        return None
    th = type_hint.strip()

    if th in ("int", "int | None", "Optional[int]"):
        return st.integers(min_value=-10000, max_value=10000)
    if th in ("float", "float | None", "Optional[float]"):
        return st.floats(min_value=-1e5, max_value=1e5, allow_nan=False, allow_infinity=False)
    if th in ("str", "str | None", "Optional[str]"):
        return st.text(max_size=50)
    if th in ("bool", "bool | None"):
        return st.booleans()
    if th in ("list[int]", "List[int]"):
        return st.lists(st.integers(min_value=-1000, max_value=1000), max_size=30)
    if th in ("list[float]", "List[float]"):
        return st.lists(st.floats(min_value=-1e4, max_value=1e4, allow_nan=False, allow_infinity=False), max_size=30)
    if th in ("list[str]", "List[str]"):
        return st.lists(st.text(max_size=20), max_size=20)
    if th in ("dict[str, int]", "Dict[str, int]"):
        return st.dictionaries(st.text(max_size=10), st.integers(min_value=-1000, max_value=1000), max_size=15)
    if th in ("tuple[int, ...]", "Tuple[int, ...]"):
        return st.tuples(st.integers(), st.integers())

    # Unsupported or complex type hint
    return None


def extract_signature_info(func_obj: Any, signature_str: Optional[str] = None) -> Tuple[Dict[str, str], Optional[str]]:
    """Read only declared parameter and return annotations; never invent types."""
    param_types: Dict[str, str] = {}
    return_type: Optional[str] = None

    import inspect
    try:
        sig = inspect.signature(func_obj)
        for name, param in sig.parameters.items():
            if param.annotation is not inspect.Parameter.empty:
                param_types[name] = getattr(param.annotation, "__name__", str(param.annotation))
        if sig.return_annotation is not inspect.Signature.empty:
            return_type = getattr(sig.return_annotation, "__name__", str(sig.return_annotation))
    except Exception:
        pass

    # The interface signature is authoritative when the generated function drops
    # annotations. Parse it to retain declared types instead of silently assuming int.
    if signature_str:
        try:
            tree = ast.parse(f"{signature_str.strip().rstrip(':')}: pass")
            fn = next((node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)), None)
            if fn:
                for arg in fn.args.args:
                    if arg.annotation and arg.arg not in param_types:
                        param_types[arg.arg] = ast.unparse(arg.annotation)
                if fn.returns and return_type is None:
                    return_type = ast.unparse(fn.returns)
        except Exception:
            pass

    return param_types, return_type


def _type_from_literal(value: Any) -> Optional[str]:
    """Infer a narrow type from an explicit prompt literal; never invent a domain."""
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "str"
    if isinstance(value, list) and value:
        element_types = {_type_from_literal(item) for item in value}
        if len(element_types) == 1 and None not in element_types:
            return f"list[{next(iter(element_types))}]"
    if isinstance(value, tuple) and value and all(isinstance(item, int) and not isinstance(item, bool) for item in value):
        return "tuple[int, ...]"
    if isinstance(value, dict) and value and all(isinstance(key, str) for key in value):
        value_types = {_type_from_literal(item) for item in value.values()}
        if value_types == {"int"}:
            return "dict[str, int]"
    return None


def infer_prompt_types(func_obj: Any, prompt: str) -> Tuple[Dict[str, str], Optional[str]]:
    """Infer only from literal call arguments and expected values explicitly in examples."""
    try:
        import inspect
        parameters = list(inspect.signature(func_obj).parameters)
    except Exception:
        return {}, None

    observed: Dict[str, set[str]] = {}
    return_types: set[str] = set()
    for example in extract_prompt_examples(prompt, getattr(func_obj, "__name__", "")):
        try:
            call = ast.parse(example["input"], mode="eval").body
            if not isinstance(call, ast.Call):
                continue
            for index, argument in enumerate(call.args):
                if index >= len(parameters):
                    break
                inferred = _type_from_literal(ast.literal_eval(argument))
                if inferred:
                    observed.setdefault(parameters[index], set()).add(inferred)
            for keyword in call.keywords:
                if keyword.arg:
                    inferred = _type_from_literal(ast.literal_eval(keyword.value))
                    if inferred:
                        observed.setdefault(keyword.arg, set()).add(inferred)
            expected = _type_from_literal(ast.literal_eval(example["expected"]))
            if expected:
                return_types.add(expected)
        except (SyntaxError, ValueError, TypeError):
            continue

    # Conflicting examples are not sufficient evidence for a single strategy.
    params = {name: next(iter(types)) for name, types in observed.items() if len(types) == 1}
    result_type = next(iter(return_types)) if len(return_types) == 1 else None
    return params, result_type


def extract_allowed_exceptions(prompt: str, docstring: str) -> List[str]:
    """Finds expected exception types explicitly mentioned in prompt or docstring."""
    allowed: List[str] = []
    combined = f"{prompt}\n{docstring}".lower()
    for exc in ["valueerror", "typeerror", "keyerror", "indexerror", "zerodivisionerror", "runtimeerror"]:
        if f"raise {exc}" in combined or f"raises {exc}" in combined or f"raise a {exc}" in combined:
            allowed.append(exc.capitalize())
            if exc == "valueerror": allowed.append("ValueError")
            if exc == "typeerror": allowed.append("TypeError")
            if exc == "zerodivisionerror": allowed.append("ZeroDivisionError")
    return allowed


def _is_expected_input_rejection(exc: Exception) -> bool:
    """Recognize clearly intentional ValueError validation, not arbitrary runtime errors."""
    if not isinstance(exc, ValueError):
        return False
    message = str(exc).lower()
    validation_phrases = (
        "cannot be negative", "must be non-negative", "must be nonnegative",
        "must be positive", "must be greater than", "out of range",
        "invalid input", "invalid value", "must be between",
    )
    return any(phrase in message for phrase in validation_phrases)


def run_fuzz_check(func_obj: Any, prompt: str, docstring: str, signature_str: Optional[str] = None) -> Dict[str, Any]:
    """Run bounded Hypothesis examples using declared argument/return types only."""
    empty = {
        "executed": False, "inputsTried": 0, "successfulCalls": 0,
        "hasUnexpectedException": False, "expectedRejections": 0,
        "hasWrongReturnType": False, "wrongReturnTypeCount": 0,
        "returnTypeChecked": False, "expectedReturnType": None,
        "observedReturnTypes": [], "unexpectedExceptions": [],
        "expectedExceptions": [], "slowCallCount": 0,
        "durationThresholdMs": 1000, "maxDurationMs": 0,
        "hasTimeout": False, "timedOut": False,
        "harnessError": None, "inputTypeSource": None,
        "failureDetails": "", "warnings": []
    }
    if not HAS_HYPOTHESIS:
        empty["failureDetails"] = "Hypothesis is not installed; fuzz check did not run."
        empty["warnings"] = ["Hypothesis not installed in environment."]
        return empty

    param_types, return_type = extract_signature_info(func_obj, signature_str)
    prompt_param_types, prompt_return_type = infer_prompt_types(func_obj, prompt)
    inferred_parameters: List[str] = []
    for name, hint in prompt_param_types.items():
        if name not in param_types:
            param_types[name] = hint
            inferred_parameters.append(name)
    if return_type is None and prompt_return_type is not None:
        return_type = prompt_return_type

    strategy_sources = []
    if any(name not in inferred_parameters for name in param_types):
        strategy_sources.append("declared annotations")
    if inferred_parameters:
        strategy_sources.append("literal prompt examples")
    input_type_source = " + ".join(strategy_sources) if strategy_sources else None

    strategies_dict: Dict[str, Any] = {}
    unsupported: List[str] = []
    for name, hint in param_types.items():
        strategy = get_strategy_for_type(hint)
        if strategy is None:
            unsupported.append(f"{name}: {hint}")
        else:
            strategies_dict[name] = strategy

    warnings: List[str] = []
    if unsupported:
        warnings.append("Unsupported declared parameter type(s), not fuzzed: " + ", ".join(unsupported))
    if not strategies_dict:
        empty["inputTypeSource"] = input_type_source
        empty["failureDetails"] = "Fuzz check not run: no supported annotation or explicit prompt-example parameter types were available."
        empty["warnings"] = warnings + [empty["failureDetails"]]
        return empty

    return_classes = {
        "int": int, "float": (int, float), "str": str,
        "bool": bool, "list": list, "list[int]": list,
        "list[float]": list, "list[str]": list, "dict": dict,
        "dict[str, int]": dict, "tuple[int, ...]": tuple,
    }
    expected_class = return_classes.get((return_type or "").strip())
    completed = 0
    successful = 0
    expected_exceptions: List[str] = []
    unexpected_exceptions: List[str] = []
    wrong_returns: List[str] = []
    observed_return_types: List[str] = []
    slow_calls: List[str] = []
    durations: List[float] = []
    allowed_exceptions = {name.lower() for name in extract_allowed_exceptions(prompt, docstring)}

    def fuzz_target(**kwargs):
        nonlocal completed, successful
        completed += 1
        started = time.perf_counter()
        try:
            result = func_obj(**kwargs)
            elapsed_ms = (time.perf_counter() - started) * 1000
            durations.append(elapsed_ms)
            successful += 1
            result_type = type(result).__name__
            if result_type not in observed_return_types:
                observed_return_types.append(result_type)
            if elapsed_ms > 1000:
                slow_calls.append(f"{elapsed_ms:.1f} ms for input {kwargs!r}")
            if expected_class is not None and not isinstance(result, expected_class):
                wrong_returns.append(
                    f"Input {kwargs!r}: declared {return_type}, got {result_type} ({result!r})"
                )
        except Exception as exc:
            elapsed_ms = (time.perf_counter() - started) * 1000
            durations.append(elapsed_ms)
            name = type(exc).__name__
            detail = f"{name} on input {kwargs!r}: {exc}"
            if _is_expected_input_rejection(exc) or name.lower() in allowed_exceptions:
                expected_exceptions.append(detail)
            else:
                unexpected_exceptions.append(detail)
            if elapsed_ms > 1000:
                slow_calls.append(f"{elapsed_ms:.1f} ms for input {kwargs!r}")

    harness_error = None
    try:
        settings(max_examples=50, deadline=None, database=None)(
            given(**strategies_dict)(fuzz_target)
        )()
    except Exception as exc:
        harness_error = f"Hypothesis runner error: {type(exc).__name__}: {exc}"
        warnings.append(harness_error)

    slow_count = len(slow_calls)
    wrong_count = len(wrong_returns)
    unexpected_count = len(unexpected_exceptions)
    details = [f"Completed {completed} generated input(s); {successful} returned normally"]
    if expected_exceptions:
        details.append(f"Observed {len(expected_exceptions)} documented/validation exception(s)")
    if unexpected_count:
        details.append(f"Observed {unexpected_count} unexpected exception(s)")
    if expected_class is None:
        details.append("Return type not checked: no supported return annotation or literal prompt-example output was available")
    elif wrong_count:
        details.append(f"{wrong_count} return value(s) violated declared type {return_type}")
    else:
        details.append(f"All {successful} returned value(s) matched declared type {return_type}")
    if durations:
        details.append(f"Slow-call threshold: 1000 ms; maximum observed: {max(durations):.1f} ms")
    if slow_count:
        details.append(f"{slow_count} call(s) exceeded the measured slow-call threshold")

    for item in unexpected_exceptions[:5]:
        warnings.append("[fuzz check] Unexpected exception: " + item)
    for item in wrong_returns[:5]:
        warnings.append("[fuzz check] Wrong return type: " + item)
    if slow_count:
        warnings.extend("[fuzz check] Slow call: " + item for item in slow_calls[:3])

    return {
        "executed": completed > 0,
        "inputsTried": completed,
        "successfulCalls": successful,
        "hasUnexpectedException": unexpected_count > 0,
        "expectedRejections": len(expected_exceptions),
        "expectedExceptionCount": len(expected_exceptions),
        "expectedExceptions": expected_exceptions[:10],
        "unexpectedExceptionCount": unexpected_count,
        "unexpectedExceptions": unexpected_exceptions[:10],
        "hasWrongReturnType": wrong_count > 0,
        "wrongReturnTypeCount": wrong_count,
        "returnTypeChecked": expected_class is not None,
        "expectedReturnType": return_type if expected_class is not None else None,
        "observedReturnTypes": observed_return_types,
        "slowCallCount": slow_count,
        "durationThresholdMs": 1000,
        "inputTypeSource": input_type_source,
        "maxDurationMs": round(max(durations), 1) if durations else None,
        "hasTimeout": False,
        "timedOut": False,
        "harnessError": harness_error,
        "failureDetails": "; ".join(details),
        "warnings": warnings
    }


# ─────────────────────────────────────────────────────────────────────────────
# CLI Entrypoint for Execution by Backend
# ─────────────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing input JSON configuration path"}))
        sys.exit(1)

    config_path = sys.argv[1]
    with open(config_path, "r", encoding="utf-8-sig") as f:
        config = json.load(f)

    prompt = config.get("prompt", "")
    solution_code = config.get("solutionCode", "")
    signature_str = config.get("signature")
    func_name = config.get("funcName", "solution")

    # Write solution to local temp namespace and import
    loc_sol: Dict[str, Any] = {}
    try:
        exec(compile(solution_code, "solution.py", "exec"), loc_sol)
    except Exception as e:
        print(json.dumps({
            "promptExamples": {"executed": False, "warnings": [f"Could not load solution.py: {e}"]},
            "fuzzCheck": {"executed": False, "warnings": [f"Could not load solution.py: {e}"]},
            "allWarnings": [f"Solution syntax/load error: {e}"]
        }))
        return

    # Find the function object
    func_obj = loc_sol.get(func_name)
    if not callable(func_obj):
        # Find first callable
        for k, v in loc_sol.items():
            if callable(v) and not k.startswith("_"):
                func_obj = v
                func_name = k
                break

    if not callable(func_obj):
        print(json.dumps({
            "promptExamples": {"executed": False, "warnings": ["No callable function found in solution.py"]},
            "fuzzCheck": {"executed": False, "warnings": ["No callable function found in solution.py"]},
            "allWarnings": ["No callable function found in solution."]
        }))
        return

    docstring = getattr(func_obj, "__doc__", "") or ""

    # 1. Check 1: Prompt Examples
    examples = extract_prompt_examples(prompt, func_name)
    prompt_res = run_prompt_examples(func_obj, examples)

    # 2. Check 2: Fuzz Check
    fuzz_res = run_fuzz_check(func_obj, prompt, docstring, signature_str)

    all_warnings = prompt_res.get("warnings", []) + fuzz_res.get("warnings", [])
    output = {
        "promptExamples": prompt_res,
        "fuzzCheck": fuzz_res,
        "allWarnings": all_warnings
    }

    print(json.dumps(output))

if __name__ == "__main__":
    main()
