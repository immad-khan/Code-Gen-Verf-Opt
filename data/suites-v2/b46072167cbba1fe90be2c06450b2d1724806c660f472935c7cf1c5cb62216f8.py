import pytest
import subprocess
import sys

CASES = [('50 50\n175 1571 1423 1837 1228 1923 1369 1875 1105 1762 203 1011 1596 1500 1213 950 557 451 8 390 1704 606 1084 227 1911 1189 795 481 1510 1862 348 1352 69 387 697 595 330 274 721 1842 1836 1164 1031 1880 281 1150 256 1853 1233 1499\n1977 1404 1816 1031 1712 390 328 1646 342 462 685 523 435 1548 1383 1649 690 538 1291 1558 720 1145 307 1219 321 109 825 37 1836 989 1360 15 1610 852 923 1734 250 1539 612 1059 96 28 1415 293 1490 1016 1700 908 730 1395\n244736879\n', '450\n'), ('50 50\n175 1571 1423 1837 1228 1923 1369 1875 1105 1762 203 1011 1596 1500 1213 950 557 451 8 390 1704 606 1084 227 1911 1189 795 481 1510 1862 348 1352 69 387 697 595 330 274 721 1842 1836 1164 1031 1880 281 1150 256 1853 1233 1499\n1977 1404 1816 1031 1712 390 328 1646 342 462 685 523 435 1548 1383 1649 690 538 1291 1558 720 1145 307 1219 321 109 825 37 1836 989 1360 15 1610 852 923 1734 250 1539 612 1059 96 28 1415 293 1490 1016 1700 908 730 1395\n976257664\n', '1305\n'), ('3 3\n1 2 3\n1 2 3\n9\n', '4\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'Itzsc', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
