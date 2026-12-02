import pytest
import subprocess
import sys

CASES = [('5\n1\n3\n5\n74730\n1\n4\n5\n49554\n2\n59\n', '2\n-\n2\n-\n22\n'), ('5\n4\n6148\n1\n7\n5\n49522\n3\n882\n2\n51\n', '2112\n2\n-\n221\n21\n'), ('5\n12\n040425524644\n1\n0\n9\n123456789\n2\n98\n3\n987\n', '121212211211\n1\n222222222\n21\n-\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'LUoYC', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
