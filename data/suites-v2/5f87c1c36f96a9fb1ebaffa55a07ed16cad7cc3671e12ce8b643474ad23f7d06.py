import pytest
import subprocess
import sys

CASES = [('11 12\nltgcsxhskvqa\ngfmpmwpgckzq\nxkavqlshtcsg\ndtqxczxxdkrw\nwcqkzggdfpmm\nrwyhvpyprfnz\nprzfnrpywhvy\nfpnwzdacpbtp\nymqbtymmmbtq\nzdwkrdxxtxcq\ndppbtfcadwzn\n', 'NO\n'), ('12 12\nbimonigaloaf\nfaurwlkbleht\ndexwimqxzxbb\nlxdgyoifcxid\nydxiliocfdgx\nnfoabgilamoi\nibxbdqmzxxwe\npqirylfrcrnf\nwtehfkllbura\nyfrnpflcrirq\nwvcclwgiubrk\nlkbrwgwuiccv\n', 'YES\n'), ('11 12\nmrayamlnnrly\ndnmehlkavble\nobhcgdqrmsoc\nqgrhujclnbgp\ndsgchoomrbqc\njbuprqgnlgch\nhpxsdviqsghc\nedfzogzyncro\nvgdcxhhsqpis\ngcoofernydzz\nlbhemdlvanke\n', 'YES\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'ivhky', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
