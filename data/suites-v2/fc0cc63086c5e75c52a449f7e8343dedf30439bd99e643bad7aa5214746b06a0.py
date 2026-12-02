import pytest
import subprocess
import sys

CASES = [('2759 2997 1432 1998\n806940698 324355562 340283381 876543319\n', '33049528\n'), ('2 2 2 2\n13 16 3 19\n', '2\n'), ('3000 3000 10 4\n122375063 551934841 132649021 999999937\n', '218197599525055\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'yIEWX', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
