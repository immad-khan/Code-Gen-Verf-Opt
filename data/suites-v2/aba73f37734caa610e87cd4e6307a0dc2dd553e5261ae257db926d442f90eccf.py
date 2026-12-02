import pytest
import subprocess
import sys

CASES = [('2 2\n38 4\n2\n2\n', '262695910\n577931032\n'), ('5 5\n10 20 30 40 50\n2\n3\n4\n5\n3\n', '117\n665496274\n332748143\n831870317\n499122211\n'), ('2 2\n50 50\n2\n2\n', '4\n6\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'brKix', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
