import pytest
import subprocess
import sys

CASES = [('8 3 21169\n21169 105845 42338 169352 190521 148183 84676 21170\n21169 63507 63508\n', '9\n'), ('11 6 21163\n21163 126978 42326 84652 126978 169304 42326 21163 21163 21163 21164\n21163 21163 21163 105815 21163 21164\n', '15\n'), ('2 2 3\n1 1\n1 2\n', '0\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'OxpNV', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
