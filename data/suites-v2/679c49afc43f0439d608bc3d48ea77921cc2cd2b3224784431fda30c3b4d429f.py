import pytest
import subprocess
import sys

CASES = [('1\n23812 581789726\n28704 171296\n31323 30334\n', '19179\n'), ('1\n159497910 116723529\n74488 83068\n153433438 293181540\n', '1\n'), ('1\n1000000000 10\n4 4\n1000000000 1000000000\n', '1\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'jiICL', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
