"""Build self-contained pytest suites from the pinned, trusted repository datasets.

Run offline after installing requirements-prepare.txt. Never run on user uploads:
EvalPlus expected outputs are computed by executing the trusted canonical code here,
not by shipping that code to the model or to the test runner.
"""
import argparse
import base64
import marshal
import zlib
import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

# Comparison exceptions in EvalPlus 0.3.1, evalplus/eval/__init__.py.
COMPARE = '''
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import {entry} as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode({cases})))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_{entry}(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    {comparison}
'''


def plus_suite(row, dataset):
    entry = row['entry_point']
    extra = row['plus_input']
    if row['task_id'] == 'Mbpp/793' and extra == {}:
        extra = []  # Pinned v0.1.0 has no extended cases for this task.
    inputs = row['base_input'] + extra
    if not inputs or not entry.isidentifier():
        raise ValueError(f"Invalid EvalPlus record: {row['task_id']}")
    code = row['canonical_solution']
    if dataset == 'mbpp_plus':
        from evalplus.data.mbpp import mbpp_deserialize_inputs
        from evalplus.eval._special_oracle import (
            MBPP_OUTPUT_NOT_NONE_TASKS, MBPP_OUTPUT_SET_EQ_TASKS,
            _digit_distance_nums, _surface_Area,
        )
        inputs = mbpp_deserialize_inputs(row['task_id'], inputs)
    else:
        code = row['prompt'] + code
    scope = {}
    exec(code, scope)
    cases = []
    comparison = 'assert out == expected'
    for args in inputs:
        expected = scope[entry](*deepcopy(args))
        if dataset == 'mbpp_plus' and entry in MBPP_OUTPUT_NOT_NONE_TASKS:
            expected = expected is not None
            comparison = 'assert (out if isinstance(out, bool) else out is not None) == expected'
        elif dataset == 'mbpp_plus' and entry in MBPP_OUTPUT_SET_EQ_TASKS:
            comparison = 'assert set(out) == set(expected)'
        elif dataset == 'humaneval_plus' and entry == 'find_zero':
            comparison = f'assert abs(sum(c * out**i for i, c in enumerate(args[0]))) <= {row["atol"]!r}'
        elif dataset == 'mbpp_plus' and entry == 'are_equivalent':
            comparison = 'pass  # Official oracle accepts any non-raising return.'
        elif dataset == 'mbpp_plus' and entry == 'sum_div':
            comparison = 'assert out == expected or out == 0'
        elif dataset == 'mbpp_plus' and entry in ('surface_Area', 'digit_distance_nums'):
            alt = (_surface_Area if entry == 'surface_Area' else _digit_distance_nums)(*args)
            expected = (expected, alt)
            comparison = 'assert out in expected'
        else:
            comparison = ('if out != expected:\n'
                          f'            tol = {row["atol"]!r} or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)\n'
                          '            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)')
        if isinstance(expected, dict):
            expected = dict(expected)  # e.g. Counter is equal to its contents
        hashed = isinstance(expected, str) and len(expected) > 4096
        cases.append((args, hashlib.sha256(expected.encode()).digest() if hashed else expected, hashed))
    return COMPARE.format(entry=entry, cases=repr(base64.b85encode(zlib.compress(marshal.dumps(cases)))), comparison=comparison)


def literal(value):
    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except (SyntaxError, ValueError):
            pass
    return value


def apps_suite(row):
    inputs, outputs = row['inputs'], row['outputs']
    if not inputs or len(inputs) != len(outputs):
        raise ValueError(f"Invalid APPS cases: {row['problem_id']}")
    entry = re.search(r'\bdef (\w+)\s*\(', row['starter_code']).group(1)
    case_ids = '["case-%04d" % i for i in range(len(CASES))]'
    if isinstance(inputs[0], list):
        cases = [([literal(arg) for arg in args], literal(expected[0])) for args, expected in zip(inputs, outputs, strict=True)]
        return f'''import pytest
from solution import {entry}

CASES = {cases!r}
@pytest.mark.parametrize("args, expected", CASES, ids={case_ids})
def test_{entry}(args, expected):
    assert {entry}(*args) == expected
'''
    # A fresh interpreter per case supports both top-level scripts and the dataset's named zero-argument wrappers.
    driver = f"import solution; fn = getattr(solution, '{entry}', None) or getattr(solution, 'main'); fn()"
    cases = list(zip(inputs, outputs, strict=True))
    return f'''import pytest
import subprocess
import sys

CASES = {cases!r}
@pytest.mark.parametrize("stdin, expected", CASES, ids={case_ids})
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', {driver!r}], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
'''


def _json_safe_example(value):
    """Preserve common non-JSON benchmark input types in task-record metadata."""
    if isinstance(value, complex):
        return {"__tivr_complex__": [value.real, value.imag]}
    if isinstance(value, bytes):
        return {"__tivr_bytes__": value.hex()}
    if isinstance(value, tuple):
        return {"__tivr_tuple__": [_json_safe_example(item) for item in value]}
    if isinstance(value, set):
        return {"__tivr_set__": [_json_safe_example(item) for item in sorted(value, key=repr)]}
    if isinstance(value, frozenset):
        return {"__tivr_frozenset__": [_json_safe_example(item) for item in sorted(value, key=repr)]}
    if isinstance(value, list):
        return [_json_safe_example(item) for item in value]
    if isinstance(value, dict):
        if not all(isinstance(key, str) for key in value):
            return {"__tivr_dict__": [[_json_safe_example(k), _json_safe_example(v)]
                                       for k, v in value.items()]}
        return {key: _json_safe_example(item) for key, item in value.items()}
    return value


def build_verification_metadata(row, dataset):
    """Attach a hidden trusted-reference differential oracle to function tasks.

    The source is never interpolated into the model prompt; it is consumed only
    by the verifier's isolated generated test module. APPS stdin/stdout programs
    do not get random differential inputs because their valid input grammar is
    problem-specific and cannot safely be inferred from the type of a string.
    """
    if dataset == 'humaneval_plus':
        function = row.get('entry_point')
        reference_source = row.get('prompt', '') + row.get('canonical_solution', '')
        examples = row.get('base_input', []) + (row.get('plus_input', []) or [])
    elif dataset == 'mbpp_plus':
        function = row.get('entry_point')
        reference_source = row.get('canonical_solution', '')
        extra = row.get('plus_input', []) or []
        if isinstance(extra, dict):
            extra = []
        examples = row.get('base_input', []) + extra
        try:
            from evalplus.data.mbpp import mbpp_deserialize_inputs
            examples = mbpp_deserialize_inputs(row.get('task_id', ''), examples)
        except (ImportError, KeyError, TypeError, ValueError):
            pass
    elif dataset.startswith('apps'):
        inputs = row.get('inputs') or []
        if not inputs or not isinstance(inputs[0], list):
            return None  # stdin/stdout problem; no sound generic generator
        match = re.search(r'\bdef (\w+)\s*\(', row.get('starter_code', ''))
        if not match:
            return None
        function = match.group(1)
        reference_source = row.get('canonical_solution', '')
        examples = [[literal(arg) for arg in case] for case in inputs]
    else:
        return None
    if not isinstance(function, str) or not isinstance(reference_source, str) or not examples:
        return None
    # The full oracle suite is already present as locked tests; retain only a
    # small representative sample for typed strategy inference and forced examples.
    examples = examples[:16]
    return {
        'differential': {
            'function': function,
            'reference_source': reference_source,
            'argument_examples': _json_safe_example(examples),
            'atol': row.get('atol', 0),
        }
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=Path('data'))
    parser.add_argument('--task', action='append', help='Prepare just these task IDs (fixtures); default: all.')
    parser.add_argument('--tasks-out', type=Path, help='Also write a Task_Record JSONL for the paired TIVR runner.')
    datasets = ('humaneval_plus', 'mbpp_plus', 'apps_plus_selected')
    parser.add_argument('--dataset', choices=datasets, action='append')
    args = parser.parse_args(argv)
    out = args.data / 'suites-v2'
    out.mkdir(exist_ok=True)
    raw_paths = {(args.data / f'{name}.jsonl').resolve() for name in datasets}
    if args.tasks_out and args.tasks_out.resolve() in raw_paths:
        parser.error('Task_Record output must not overwrite a raw benchmark dataset')
    tasks_path = args.tasks_out.with_suffix('.tmp') if args.tasks_out else None
    if tasks_path:
        tasks_path.write_text('', encoding='utf8')
    for dataset in args.dataset or datasets:
        for line in (args.data / f'{dataset}.jsonl').read_text().splitlines():
            digest = hashlib.sha256(line.encode()).hexdigest()
            row = json.loads(line)
            if args.task and (row.get('task_id') or row.get('problem_id')) not in args.task:
                continue
            suite = apps_suite(row) if dataset.startswith('apps') else plus_suite(row, dataset)
            compile(suite, '<suite>', 'exec')
            path = out / f'{digest}.py'
            tmp = path.with_suffix('.tmp')
            tmp.write_text(suite, encoding='utf8')
            tmp.replace(path)
            if tasks_path:
                task = {'task_id': row.get('task_id') or row['problem_id'], 'prompt': row['prompt'], 'hidden_tests': suite}
                verification = build_verification_metadata(row, dataset)
                if verification:
                    task['verification'] = verification
                with tasks_path.open('a', encoding='utf8') as stream:
                    stream.write(json.dumps(task) + '\n')
        print(f'Prepared {dataset}', flush=True)
    if tasks_path:
        tasks_path.replace(args.tasks_out)


if __name__ == '__main__':
    main()
