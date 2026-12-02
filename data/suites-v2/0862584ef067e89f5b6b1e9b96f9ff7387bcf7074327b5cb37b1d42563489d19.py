import pytest
import subprocess
import sys

CASES = [('2\nox\n.o\n', 'YES\nxxx\n.ox\nx.x\n'), ('8\n..x.xxx.\nx.x.xxxx\nxxxxxxox\nxxoxxxxx\n.xxxx.x.\nx.xxx.x.\n..x..xx.\n.xx...x.\n', 'YES\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\nxxxxx..x.xxx.xx\nx..x.x.x.xxxxxx\nxx.x.xxxxxxxxxx\nxxxxxxxoxxxxxxx\nxxxxx.xxxx.x.xx\nx.xxxx.x.x.x.xx\nxx.xx..x..xx.xx\nx..x..xx...x.xx\nx.xx...x.xxxxxx\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\n'), ('8\noxxxxxxx\nxoxxxoxx\nxx...x..\nxx...x..\nxx...x..\nxx...x..\noxxxxxxx\nxx...x..\n', 'YES\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxx\nxxxxxxxxx...x..\nxxxxxxxxx...x..\nxxxxxxxxx...x..\nxxxxxxxxx...x..\nxxxxxxxoxxxxxxx\nxxxx...x.......\nxxxx...x.......\nxxxx...x.......\nxxxx...x.......\nxxxxxxxxx...x..\nxxxx...x...x..x\nxxxxxxxxx...x..\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'hBrlN', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
