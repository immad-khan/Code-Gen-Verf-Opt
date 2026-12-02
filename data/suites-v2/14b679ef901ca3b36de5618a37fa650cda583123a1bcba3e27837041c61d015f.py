import pytest
import subprocess
import sys

CASES = [('82\n8889809888888888485881851986857288588888888881988888868888836888887858888888888878\n', '7\n'), ('54\n438283821340622774637957966575424773837418828888614203\n', '4\n'), ('30\n888888888888888888888888888888\n', '2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'NfBqc', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
