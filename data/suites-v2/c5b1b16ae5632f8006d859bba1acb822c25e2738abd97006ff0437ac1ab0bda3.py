import pytest
import subprocess
import sys

CASES = [('4\n3 6\n2 -1\n4 -1\n1 8\n', 'No\n'), ('74\n80 -1\n43 46\n-1 66\n10 -1\n109 110\n14 -1\n121 124\n-1 126\n138 141\n96 97\n132 -1\n73 74\n21 -1\n-1 135\n-1 71\n-1 45\n54 77\n-1 88\n55 -1\n-1 83\n130 131\n34 -1\n47 -1\n-1 -1\n116 125\n117 -1\n79 -1\n99 -1\n98 103\n-1 -1\n100 101\n-1 58\n-1 140\n52 53\n72 75\n63 64\n35 38\n4 5\n27 -1\n145 146\n2 3\n-1 142\n-1 70\n32 49\n133 136\n-1 -1\n12 111\n-1 6\n60 -1\n78 89\n-1 -1\n29 90\n-1 148\n17 20\n30 51\n143 -1\n-1 108\n-1 68\n62 65\n-1 -1\n128 129\n15 -1\n118 119\n7 8\n26 91\n94 -1\n-1 115\n33 42\n31 50\n13 106\n113 -1\n-1 37\n23 104\n122 123\n', 'No\n'), ('2\n1 4\n2 3\n', 'No\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'druqY', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
