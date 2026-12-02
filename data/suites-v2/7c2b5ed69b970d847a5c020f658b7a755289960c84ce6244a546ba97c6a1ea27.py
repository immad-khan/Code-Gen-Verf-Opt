import pytest
import subprocess
import sys

CASES = [('1\n94109029405\n', '114306868781\n'), ('7\n1\n7\n9\n5\n6\n10\n4\n', '9\n17\n13\n21\n4\n42\n2\n'), ('50\n415546\n6493493\n5136540\n6965643\n8466744\n3329383\n9711334\n9543203\n4478668\n375580\n1919986\n1906588\n2651062\n6256271\n1372732\n5775823\n7301593\n4894751\n189902\n5406338\n8281625\n3220812\n7228487\n965119\n6142296\n3854700\n685373\n9076805\n5770856\n9690466\n6965459\n6120825\n2706148\n7123642\n8323362\n4901105\n4138289\n5897583\n6454782\n1044857\n9693372\n9648933\n672868\n6725325\n5179595\n3710846\n4844826\n5742620\n1917887\n2746786\n', '99999\n3787651\n2509597\n3516786\n96025\n6352070\n126398\n921114\n85899\n182804\n1075899\n4859997\n6250277\n71876\n533344\n6651457\n25579\n6121058\n1161796\n2314211\n111608\n21607\n74715\n787759\n300906\n2682678\n173998\n1416485\n6607691\n208322\n5388255\n2425068\n4583381\n2514335\n7727484\n6713746\n655121\n1441264\n2956660\n2630768\n657344\n4219039\n1536881\n2699630\n1313340\n1775060\n3852150\n3643597\n4979359\n1055884\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'yJeNn', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
