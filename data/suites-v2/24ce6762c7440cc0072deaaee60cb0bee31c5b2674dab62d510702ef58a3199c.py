
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_multiply_prime as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`(!IWGiZ9LMol8%spuCd93=ZV7Q;&3058x24+F%W)Gm8iL;S7EGbuQmHXE63nNW$v5BM|9GCsgxMen(#bGUc;$-=k4)y5S__ZmKPrXFNOnNO&?2-3?b0)aTZMK=Hsb1_A*hzRdR#ly1T9flgByg};<Q(UYl&0tIEtcw3Zb_+<(rva4K>j7g1Rqgg5(iyl0C<vh~zrc6ZE_$*@?U1e235(b(Pee<Eq$fisUEB4csO3KA<b;6uPCSUo#1nKv}3KerLG@diIj+<97S0d!cTc^S$B*=s63GK{HSq>Sn?-6Xw`#A2))#<33MFZZfZ&v#;Prp@4rZMcq7GKQV6scaPg*LKn#glH0gPTm|m^$9)6J&0p&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_multiply_prime(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
