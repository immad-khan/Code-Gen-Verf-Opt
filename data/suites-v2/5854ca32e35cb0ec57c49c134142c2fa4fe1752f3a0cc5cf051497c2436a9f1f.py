import pytest
import subprocess
import sys

CASES = [('3 2\nop\nhop\ncop\n', 'First\n'), ('5 6\nabas\ndsfdf\nabacaba\ndartsidius\nkolobok\n', 'Second\n'), ('4 1\naa\naba\nba\nbba\n', 'Second\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'fbknE', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
