import pytest
import subprocess
import sys

CASES = [('5 1\n4 1\n3 1\n5 1\n1 2\n', 'Yes\n'), ('16 2\n1 12\n2 12\n3 12\n4 13\n5 13\n6 13\n7 16\n8 16\n9 15\n10 15\n11 15\n12 14\n13 14\n16 14\n15 14\n', 'No\n'), ('8 2\n8 2\n2 5\n5 1\n7 2\n2 4\n3 5\n5 6\n', 'No\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'CSjXz', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
