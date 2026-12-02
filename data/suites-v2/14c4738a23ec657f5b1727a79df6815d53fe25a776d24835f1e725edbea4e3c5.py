import pytest
import subprocess
import sys

CASES = [('3\naaaabb\naaabbb\nabcdef\n', 'Draw\n'), ('3\naaaaa\nabcde\nabcde\n', 'Kuro\n'), ('3\nKuroo\nShiro\nKatie\n', 'Kuro\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'VRUJG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
