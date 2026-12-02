
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import highest_Power_of_2 as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UD$5O&j7=^D!5wW1-!ll>+yBiftAV4SzxNxN}U|i;<?7g=qVa9#l!raUdZ|=AG89x4U&bhQsg%D|@)!~1530dNPvD;)smLZj-{NhG>WN{M;adK8tI6}n#$-~KS)+Ztrl6w#nQ+Ilg*C}retG6DpXBT_&AWzubB{z?%z6{*5u%`g>tZzPyW^)U@CG05b#GBJocV4h(2UD~9lpEw{sC#T&FN17@Y~fZ03M-g;h2|TOH;`+*)eQcFy}B>2Pba~bXiq=V$ikN`OHQ5Y!9Qghdb-h5lEhTW6cVc<u`8sp35AomJ^?ZS?`ibJpm`n&Yq&m+o_D<00(w65p5W)Go<)#BxG3wXIvdDv4`d(Y5;@o5w1^k1;Ccg7bxbut3Lq9p6=WIttRUxeyu~s0G(nQcIS;3wNbC#b8{`anR^eg^E-tXAsplMsizsws?GkQ2g3~ed9H6HL??2G9j(1;!FEb>6Q~Fat')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_highest_Power_of_2(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
