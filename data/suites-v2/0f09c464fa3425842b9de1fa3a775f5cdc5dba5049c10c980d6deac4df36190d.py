
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import amicable_numbers_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U^$4UbM5P;!`HFlF26%@RQ*u7f7UciRE_d~9^3icZ7`}qKpHxN&*f~fl)GFg6R{weIfrXrC@bM9+S@Rxea4Z?fyIQl~>nu3ry`X$-@uMqrxb1K6*soQuEJ{td!8^|@}E=;m(K}hHS>6P7ptU}hqBvr*0o8)Ae=PFDV{`c9!af#ys660Flcm;Eus(Z{2+^?G3EJKp?I>)n3)e>X}lE7Tf7H9OT!P5cR#r()M5?nP(RT=YCQ?*F<B1k*tQalS(6++^8O7QHFlO!h=&PnId>i}{Hsf7$f`XD2aR!9q^ioKqAH!7(rfD}X8FxPOgL8>Ys^N>!=#hB-)>V-_=d1m(^s_G%Lka5TiWE9c>>0-htn+}k3%2#>9UL{o3VxC~0Qb<2!4D&JbyfDu+o^D7FWQtyO!4}!?Ej|IQs!YZ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_amicable_numbers_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
