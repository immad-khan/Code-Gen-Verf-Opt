import pytest
import subprocess
import sys

CASES = [('2 1\n1 2\n', '1\nAE\n'), ('51 50\n4 34\n50 28\n46 41\n37 38\n29 9\n4 29\n38 42\n16 3\n34 21\n27 39\n34 29\n22 50\n14 47\n23 35\n11 4\n26 5\n50 27\n29 33\n18 14\n42 24\n18 29\n28 36\n17 48\n47 51\n51 37\n47 48\n35 9\n23 28\n41 36\n34 6\n8 17\n7 30\n27 23\n41 51\n19 6\n21 46\n11 22\n21 46\n16 15\n1 4\n51 29\n3 36\n15 40\n17 42\n29 3\n27 20\n3 17\n34 10\n10 31\n20 44\n', '13\nAAEEAEAAEEEAAEAEEEEEEEEEAEEEEEEAEEEEEEEEEEAEAEEEAEE\n'), ('5 6\n1 4\n4 3\n5 4\n4 3\n2 3\n1 5\n', '2\nAAEEE\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'mHAUD', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
