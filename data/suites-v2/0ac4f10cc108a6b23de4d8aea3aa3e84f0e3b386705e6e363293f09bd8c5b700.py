import pytest
import subprocess
import sys

CASES = [('25 38 900878039\n', '38\n5655545\n464939347\n500668393\n269881226\n392721252\n665197363\n554583516\n778381832\n863024566\n587384571\n782714127\n393342842\n782714127\n587384571\n863024566\n778381832\n554583516\n665197363\n392721252\n269881226\n500668393\n464939347\n5655545\n38\n'), ('1 2 1000000007\n', '2\n'), ('1 1 1000000009\n', '1\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'tXiGl', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
