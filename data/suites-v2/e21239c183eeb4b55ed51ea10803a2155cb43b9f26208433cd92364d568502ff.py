import pytest
import subprocess
import sys

CASES = [('0 28287 52158 19163 10096\n93438 0 19260 88892 12429\n22525 60034 0 78163 18126\n11594 8506 56066 0 17732\n59561 82486 23419 57406 0\n', '654636\n'), ('0 46183 30304 63049 13191\n37244 0 23076 12594 43885\n98470 1788 0 37335 7775\n33822 50804 27921 0 56734\n38313 67579 77714 46687 0\n', '666175\n'), ('0 35310 30842 63415 91022\n30553 0 25001 38944 92355\n48906 33736 0 96880 80893\n80507 79652 45299 0 38212\n72488 77736 19203 56436 0\n', '953303\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'LvRNf', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
