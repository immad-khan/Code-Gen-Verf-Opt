import pytest
import subprocess
import sys

CASES = [('5 2 20\n2 3 1 84578\n1 4 0 7182\n2 4 1 25494\n1 5 0 81831\n1 3 1 14734\n1 4 1 39268\n1 5 1 594\n3 5 0 27228\n1 2 0 95\n2 3 0 56166\n2 5 0 87980\n4 5 0 56559\n2 4 0 46228\n3 5 1 61412\n1 3 0 10258\n3 4 0 77949\n4 5 1 97604\n3 4 1 20460\n1 2 1 28731\n2 5 1 46448\n', '451476\n'), ('10 1 45\n1 3 0 2\n4 10 0 2\n2 7 0 3\n4 5 0 2\n7 8 0 5\n4 9 0 5\n3 8 0 2\n6 8 0 4\n8 9 0 4\n3 9 0 3\n1 4 0 2\n2 6 0 5\n6 9 0 4\n8 10 0 4\n3 6 0 2\n1 6 0 5\n7 10 0 2\n1 8 0 2\n5 6 0 3\n3 5 0 3\n3 4 0 2\n9 10 0 2\n5 8 0 4\n6 7 0 3\n4 7 0 3\n6 10 0 4\n5 7 0 2\n2 3 0 3\n3 7 0 2\n7 9 0 5\n5 9 0 2\n2 9 0 4\n1 9 0 4\n4 6 0 2\n1 7 0 2\n2 10 0 5\n2 8 0 5\n3 10 0 5\n4 8 0 4\n1 10 0 5\n2 5 0 5\n5 10 0 5\n1 2 0 2\n2 4 0 5\n1 5 0 4\n', '153\n'), ('6 2 30\n5 6 0 81050\n3 4 1 15690\n4 6 1 70044\n2 6 0 11980\n1 2 1 91254\n2 6 1 66232\n2 3 1 60429\n4 6 0 36547\n3 4 0 67241\n1 5 0 62292\n3 5 1 19256\n1 3 1 17821\n3 6 0 67551\n2 5 1 70976\n1 5 1 5551\n1 4 0 91196\n2 4 0 67885\n5 6 1 87313\n1 2 0 82447\n2 3 0 65594\n1 6 1 68337\n4 5 0 7513\n3 6 1 58460\n4 5 1 83844\n1 3 0 40769\n1 6 0 40322\n3 5 0 91193\n1 4 1 98698\n2 5 0 12307\n2 4 1 13626\n', '938882\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'EMdlL', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
