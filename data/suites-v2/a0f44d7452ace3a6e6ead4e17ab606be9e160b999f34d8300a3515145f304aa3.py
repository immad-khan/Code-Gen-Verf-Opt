import pytest
import subprocess
import sys

CASES = [('179\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n', '3'), ('20\n281474976710658 1075838976 281477124194304 2147487744 35184372285440 8196 2228224 4112 9042383626829824 275012190208 1342177280 8858370048 8589950976 1125899906850816 274877906960 6 2199023255808 1125900041060352 9009398277996544 16640\n', '10'), ('25\n4398046511360 562949957615616 17179885568 70403103916032 4398048608256 262152 5242880 281474976710657 268435968 72057594037928064 8796093022209 1048704 633318697598976 72057611217797120 171798691840 35184372089088 40960 8796093153280 163840 137438953480 281474976711168 270336 2251799815782400 2251800082120704 35184372105216\n', '25')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'pKlTW', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
