
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_Sum_Of_Powers_Of_Two as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sMIa0$w6hvi7wpI+@SPF>2Y&RfPN<lf}1fqz10uIAY%pnL&0z~El!@ln>F{ldbKS3bLJ>CER?wN6S%`l9n)h+0c^7X3~{US%dqCP51E^c&Iojw;oBuSDX{cL3D9$a15WnBtT)@0B1p04}(VH#XBxz-|Uk&W-<^e9_5F}Vs?w{W}*bOUq^bOltw4!wi>kSO(S|C6+s%VJ5-siKrq3?aupW)_in58R;isv7d#(>YFV&H<`lfi8hwBvLimIlh2$N20cg+g3)d5|Su%alk!;djr~rvnp=>CzQi-y81$09X?$-U3o}5fcr24WW#lcv>tl8@HvC&qp~hNH#c`~kALo+M}=zQKR=5ETi6vJo&%sK?9nt_2Doc;;KsmBAnPQY&BK|G6Pf~d1TQO?w~0h&Q1*bvF+IS95ZRAW7b3$Vx>O`;+vs_SF3aFf;rblPB`8mz>_EAYI{OCQVYI;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_Sum_Of_Powers_Of_Two(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
