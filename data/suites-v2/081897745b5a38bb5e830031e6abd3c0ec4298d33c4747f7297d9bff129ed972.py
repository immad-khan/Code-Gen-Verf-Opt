import pytest
import subprocess
import sys

CASES = [('576460752303423488 576460752303423488 351082447248993993 1000\n', '351082447248993993\n'), ('962768465676381898 72057594037927936 586039918340257175 256\n', '586039918340257175\n'), ('23925738098196565 23925738098196565 23925738098196565 1000\n', '23925738098196565\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'Lvamt', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
