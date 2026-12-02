import pytest
import subprocess
import sys

CASES = [('11010110000100100101111110111001001010011000011011000010010100111010101000111010011101101111110001111000101000001100011101110100\n', '1110110000100100101111110111001001010011000011011000010010100111010101000111010011101101111110001111000101000001100011101110100\n'), ('11110111011100000000\n', '1111111011100000000\n'), ('110010\n', '11010\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'CaFeb', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
