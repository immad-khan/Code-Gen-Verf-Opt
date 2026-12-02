import pytest
import subprocess
import sys

CASES = [('8\nP Y W G Y W Y Y\n', 'Four\n'), ('100\nG G G G G W W W W W W G W G G G W G P W W W W G G W G W G W W W W W W G W G G W W G W G W G W G W G W G G W W G W W G W G W G G G W W G G W G W W G G G P W G P G G G G G G W W G W W W G W G G W P G G\n', 'Three\n'), ('9\nG W W G P W P G G\n', 'Three\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'iPvUG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
