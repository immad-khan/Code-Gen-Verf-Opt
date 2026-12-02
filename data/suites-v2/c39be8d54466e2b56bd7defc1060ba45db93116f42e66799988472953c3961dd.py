
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_lucas as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U>xoQGY6b9f~Tt<z%aY<Z3kOV}qwTi_Q8VHH@7FN^VDv&x=3L#*V2sXZf4`Asdr0@v@!NNkYa{hsM{*dM$=Hr}u?me4^rfGNPMt48k5aQ7d`&WF3AdBgS^0UO<aE5-83?$bfDL|elhDaImIWCH52!l^XsB03HMp#@EM!b;>|8&@1%cUAW&U>9Cf>?7+9yP{P7rB89>OPSKWNuMc1=8F%MN-}ivvhkrPMJKbikj6+Pim}x`>mm7_wXuGf_#4@MQ$OBWk93|IsSx2aPqdrCnr&Jh|&!)SOs|F_)%@{!g`(Ah~x^=)k$)YrxQsQviu^6LHZ_16cRE>yy^Em-Mb-{ZJz=A0e`O')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_lucas(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
