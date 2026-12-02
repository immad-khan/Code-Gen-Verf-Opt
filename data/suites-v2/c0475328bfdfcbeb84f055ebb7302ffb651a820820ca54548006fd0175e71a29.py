import pytest
import subprocess
import sys

CASES = [('50 10234 607\n102 40 468 123 448 152 595 637 466 46 949 484 465 282 106 840 109 375 341 473 131 188 217 882 787 736 685 321 98 860 928 200 900 749 323 700 901 918 338 719 316 639 555 133 922 661 974 383 389 315\n', '986 32'), ('10 22198 912\n188 111 569 531 824 735 857 433 182 39\n', '1023 182'), ('11 1003 9\n12 5 10 8 0 6 8 10 12 14 4\n', '13 1')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'gYoXy', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
