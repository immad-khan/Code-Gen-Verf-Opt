import pytest
import subprocess
import sys

CASES = [('55\n', '499122204\n499122204\n549814466\n222266644\n783785288\n534256062\n534411833\n535148205\n538546845\n553954013\n622833117\n927351261\n264942043\n75821525\n177205692\n21229904\n146009987\n645130200\n645121870\n645086646\n644938134\n644313622\n641693718\n630726678\n584908822\n393838614\n596606999\n284655642\n596606999\n393838614\n584908822\n630726678\n641693718\n644313622\n644938134\n645086646\n645121870\n645130200\n146009987\n21229904\n177205692\n75821525\n264942043\n927351261\n622833117\n553954013\n538546845\n535148205\n534411833\n534256062\n783785288\n222266644\n549814466\n499122204\n499122204\n'), ('2\n', '1\n1\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'aQTyv', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
