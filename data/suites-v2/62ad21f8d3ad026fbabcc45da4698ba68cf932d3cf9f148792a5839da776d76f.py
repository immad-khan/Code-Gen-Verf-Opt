import pytest
import subprocess
import sys

CASES = [('-299596103140202 31 3764608725570\n', '182893232647532\n'), ('935875718885246 551601745417309 1\n', '384273973467937\n'), ('1000000000000000 1000000000000000 1000000000000000\n', '1000000000000000\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'QKEnU', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
