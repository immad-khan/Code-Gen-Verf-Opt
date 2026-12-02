import pytest
import subprocess
import sys

CASES = [('10 10\naaaaaaaaba\nbaaaaabbaa\n', '79\n'), ('100 1000000000\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbaabaabbb\nbaaaaaaaaababbbbaaabbbbbababbbbabbbabbaaaaabaabbaabbbbabaaaabbaaaabaaabaabbbabbbbbbbbabaaabbababbabb\n', '71075285949\n'), ('100 10000\naaaaaaaaabbbaaabbbabaabaaabbaabbaaabbaabaaabbaabbabababbbabbabbbaaaabbbbaaaabbaabbaaabaabbabaaaabbab\naaaaaaaaabbbaaabbbabaabaaabbaabbaaabbaabaaabbaabbabababbbabbabbbaaaabbbbaaaabbaabbaaabaabbabaaaabbab\n', '100')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'sfZXB', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
