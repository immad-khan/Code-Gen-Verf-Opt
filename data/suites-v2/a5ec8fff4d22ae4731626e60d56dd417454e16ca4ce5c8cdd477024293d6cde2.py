import pytest
import subprocess
import sys

CASES = [('40\n10 32 10 7 10 6 25 3 18 4 24 4 8 14 6 15 11 8 2 8 2 5 19 9 5 5 3 34 5 1 6 6 1 4 5 26 34 2 21 1\n35 66 54 11 58 68 75 12 69 94 80 33 23 48 45 66 94 53 25 53 83 30 64 49 69 84 73 85 26 41 10 65 23 56 58 93 58 7 100 7\n', '5 281\n'), ('70\n67 38 59 72 9 64 12 3 51 58 50 4 16 46 62 77 58 73 7 92 48 9 90 50 35 9 61 57 50 20 48 61 27 77 47 6 83 28 78 14 68 32 2 2 22 57 34 71 26 74 3 76 41 66 30 69 34 16 29 7 14 19 11 5 13 66 19 19 17 55\n69 41 84 91 10 77 12 7 70 74 55 7 30 63 66 79 89 88 10 93 89 15 91 81 41 26 65 67 55 37 73 94 34 94 47 6 90 31 100 25 69 33 2 3 43 97 37 95 35 85 3 78 50 86 30 73 34 21 32 13 21 32 11 5 13 80 23 20 17 58\n', '38 484\n'), ('77\n44 2 13 14 8 46 65 14 1 39 12 18 15 10 2 40 71 40 17 1 16 72 13 7 41 23 81 12 4 1 19 18 41 35 23 56 21 5 17 47 88 1 24 15 48 15 1 13 50 5 31 16 21 47 4 1 49 2 15 23 46 47 27 22 23 40 29 4 30 50 51 12 20 14 41 25 12\n57 16 72 59 28 80 74 19 4 60 52 52 97 20 5 69 84 66 63 38 50 79 24 84 58 92 99 36 38 97 66 79 41 48 26 95 28 38 28 72 95 71 30 15 63 17 7 69 90 29 89 40 21 83 73 24 51 14 15 74 100 88 74 27 46 61 38 4 32 52 52 51 47 51 81 75 19\n', '24 932\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RQYol', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
