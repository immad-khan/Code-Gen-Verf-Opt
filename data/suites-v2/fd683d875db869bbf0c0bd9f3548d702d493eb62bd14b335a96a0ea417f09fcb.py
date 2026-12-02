import pytest
import subprocess
import sys

CASES = [('1 0\na\n', '26\n'), ('20 2\nabracadabra\n1 10\n', '0\n'), ('100 2\nbaabbaabbbbbbbbabaabbbabbbabbabbaababbbbbbab\n1 23\n', '0\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'cdJGB', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
