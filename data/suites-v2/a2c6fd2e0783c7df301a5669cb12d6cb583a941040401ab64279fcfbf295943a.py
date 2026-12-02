import pytest
import subprocess
import sys

CASES = [('5 5\n- 2\n+ 1\n+ 2\n- 2\n+ 4\n', '2\n3 5 '), ('2 4\n+ 1\n- 2\n+ 2\n- 1\n', '0\n'), ('10 3\n+ 1\n+ 2\n- 7\n', '7\n3 4 5 6 8 9 10 ')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'XEyTw', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
