import pytest
import subprocess
import sys

CASES = [('1 323\n423 587\n', 'TLE\n'), ('11 786\n483 848\n76 939\n758 886\n256 923\n370 917\n964 795\n591 865\n127 954\n668 968\n441 875\n808 954\n', 'TLE\n'), ('22 575\n340 568\n757 218\n679 506\n417 156\n593 449\n728 537\n426 445\n991 310\n355 68\n676 355\n772 81\n857 739\n940 263\n918 211\n932 902\n868 16\n934 328\n775 325\n982 784\n431 580\n447 629\n497 202\n', '340\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'rckVi', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
