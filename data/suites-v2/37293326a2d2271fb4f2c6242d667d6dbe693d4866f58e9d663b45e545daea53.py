import pytest
import subprocess
import sys

CASES = [('10\n50096 50096 50096 50096 50096 50096 28505 50096 50096 50096\n', 'Conan\n'), ('10\n32093 36846 32093 32093 36846 36846 36846 36846 36846 36846\n', 'Conan\n'), ('1\n1\n', 'Conan\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'qIxMF', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
