import pytest
import subprocess
import sys

CASES = [('20\n30 21\n30 21\n19 13\n51 41\n40 32\n9 7\n39 31\n40 32\n21 15\n17 11\n41 33\n20 14\n30 21\n6 4\n11 9\n51 41\n51 41\n51 41\n11 9\n31 22\n', '512\n'), ('10\n3 2\n15 14\n9 8\n13 12\n5 4\n18 17\n3 2\n3 2\n15 14\n12 11\n', '6\n'), ('15\n38 33\n38 33\n21 11\n51 41\n30 21\n9 1\n21 11\n31 22\n10 2\n51 41\n51 41\n21 11\n38 33\n30 21\n11 3\n', '243\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'larcR', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
