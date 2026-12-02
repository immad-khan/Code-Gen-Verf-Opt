import pytest
import subprocess
import sys

CASES = [('3 2 100000\n1 2 1\n2 3 100000\n', '1.000000000\n'), ('4 4 3\n1 2 2\n2 4 1\n1 3 1\n3 4 2\n', '1.500000000\n'), ('5 9 5\n3 2 188619\n4 2 834845\n2 4 996667\n1 2 946392\n2 5 920935\n2 3 916558\n1 5 433923\n4 5 355150\n3 5 609814\n', '1182990.000000000\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'OaMrP', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
