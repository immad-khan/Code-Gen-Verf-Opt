import pytest
import subprocess
import sys

CASES = [('15 10\n1\nURUUUR\n15\nRRLLURRRURL\n1\nUURRLUR\n13\nLRUULUURLRRRL\n6\nLULUURULUURL\n15\nUULL\n8\nULLLULRLRUU\n8\nULRUULRUURLLRL\n5\nLLUULRLURRRULLR\n10\nLUULLRU\n', '12\n15\n7\n11\n10\n9\n4\n9\n1\n10\n'), ('7 10\n3\nLLULULLLR\n4\nLUUURLLLUURRU\n1\nULURR\n6\nLURLLLLRLR\n2\nULULURU\n7\nRRUUUURLRLR\n7\nUUURRULRRLUL\n7\nULLLRUULULR\n6\nUURRLL\n6\nRULUUULLRLLLUULL\n', '1\n6\n3\n7\n4\n5\n5\n3\n7\n1\n'), ('31 10\n12\nRRRRRRULUURR\n9\nLUUURULLLLU\n24\nLLRRLURLLU\n25\nLLUUURL\n14\nRRRRRRULU\n11\nLRLUULRUULR\n10\nULULU\n30\nLLRLLLLRULRLL\n1\nRRULRLRLLLRULR\n20\nULLULLRR\n', '15\n2\n18\n26\n14\n11\n12\n29\n1\n17\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'cAfpo', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
