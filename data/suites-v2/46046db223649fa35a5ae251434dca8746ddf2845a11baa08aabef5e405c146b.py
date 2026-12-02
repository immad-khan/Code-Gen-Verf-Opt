
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import armstrong_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${^USuz7r6oxxm46O<=vj8P#VyZ&SZT3I}Spmw1EWlRG^Gut0>0RhbDb-)jxi7ct`*Z*Ap4?8nP0O<4wigK={%)|O+&|i~gVp_~?O2F*qQP?QB-4q;y^NESUm5ZnLw;+>FAe#fA-^!>=Z5^=ke|uix5GD+-SwdCnz2H6<WGb0!UjJge2<E6*2=x}Q)O2^%yT%^1x*UyiQ=n9r$%&+mCigm6QC+#I5OP)lVWa#Yf88d4Xy*lH44{)aP1ph&x&gtuBdpQp3<pAXH1;`s&v}WX#uT(MnKJ=3Q#R5F6MYK+{2qPUlOifPz<yTN{LfH6?+dl2~azz4%7`Q2NmG|GA!nJSLWz~VHK1H6~bPR&(=UgpgvF&s6)*7rOa4_lRIJ905yP$#c%gpu`i-C2<itppe0ZlXdRRh-||D5qZFM1(fLt2CD~oS<*!=U')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_armstrong_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
