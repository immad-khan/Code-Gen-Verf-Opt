import pytest
import subprocess
import sys

CASES = [('7 1\n783 77740 34830 89295 96042 14966 21810\n', '5481\n8 2 3 4 5 6 7 \n'), ('10 5\n66220 81797 38439 54881 86879 94346 8802 59094 57095 41949\n', '2484818\n9 8 14 12 7 6 15 10 11 13 \n'), ('8 1\n3669 11274 87693 33658 58862 78334 42958 30572\n', '29352\n9 2 3 4 5 6 7 8 \n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RhZMi', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
