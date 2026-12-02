import pytest
import subprocess
import sys

CASES = [('10\n876584065 876584063 876584061 876584059 876584057 876584055 876584053 876584051 876584049 876584047\n', '876584056 876584056 876584056 876584056 876584056 876584056 876584056 876584056 876584056 876584056 '), ('10\n536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132\n', '536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132 536259132 '), ('5\n15 5 8 6 3\n', '6 6 7 7 11 ')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'UGCek', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
