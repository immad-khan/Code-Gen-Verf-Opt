import pytest
import subprocess
import sys

CASES = [('8 2 1 11 1\ndacdD cdDAA\ncdDAA dacdD\ndacdD bcCA\nbcCA B\nDDAA B\nDDAA daC\nAbCAc B\ndacdD daC\n', '7\n'), ('10 20 10 0 11\nudgbkX Xe\nXe udgbkX\nudgbkX Xe\nXe udgbkX\nudgbkX Xe\nXe udgbkX\nudgbkX Xe\nXe udgbkX\nudgbkX Xe\nXe udgbkX\n', '110\n'), ('2 2 1 2 1\nBDDB C\nC BDDB\n', '1\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'waoYV', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
