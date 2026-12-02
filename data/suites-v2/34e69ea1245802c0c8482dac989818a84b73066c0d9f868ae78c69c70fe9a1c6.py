import pytest
import subprocess
import sys

CASES = [('5\n21581303 73312811 99923326 93114466 53291492\n32 75 75 33 5\n', '1070425495\n'), ('10\n4 6 4 4 6 7 2 7 7 8\n35 50 93 63 8 59 46 97 50 88\n', '75\n'), ('10\n99999917 99999940 99999907 99999901 99999933 99999930 99999964 99999929 99999967 99999947\n93 98 71 41 13 7 24 70 52 70\n', '1305482246\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'aHQCs', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
