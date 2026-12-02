import pytest
import subprocess
import sys

CASES = [('7\nB 1\nW 1\nB 6\nB 4\nW 2\nW 4\nW 6\nW 3\nW 5\nB 7\nW 7\nB 3\nB 5\nB 2\n', '27\n'), ('4\nB 4\nW 4\nB 3\nW 3\nB 2\nW 2\nB 1\nW 1\n', '18\n'), ('8\nW 6\nB 7\nW 5\nB 2\nW 7\nW 8\nB 3\nB 1\nB 6\nW 1\nB 8\nB 5\nB 4\nW 4\nW 3\nW 2\n', '61\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'YaDzd', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
