
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import prime_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sNM^3{~6h$4JibR)4=pB+R(5rzk%?=n@%3fFmo1jV%ieL=0(96IR2)zXv>r2G{{O^Hn-B<6s?<K{&VHg>+81g<&jrYn~|0pISySD7QR>kK%Mg`?f@AX!f&8(V!e8fme*$0u8;T+;Gmy_v)A7QcDh4A|QLUO+xV_!vQ+TH_fSFCC8dz={Y5s>vlo4u!HT`OFxpj+6}!Ot$p*^UXlC*>I(*Om0PqjD9e3msxm`cUI{qwwoSpB|vBjO<;o?L=f4XiB?>XX@tkB7OlV0v#5CEJU^drGTP9t(at8R#Wi%RQ4K|6&4Y<%DrsJHJo{{Y(wv9O^vUB%erHIVf$88Yrv)xxTRz8nZUej@HK*62blN4H-moF=(nR?*14k4k*4yGGS4i!je*G$d`bA4fa03IPs%noG5<I!k80WX0h=f*%$uQa0rdxDb|SkJu<yqJ+k?`jA57adroT%35Llgn)f{{!_y+kq*Y<X%Y<3I(M%zHAs9cW;5<nx^Vp{nA0P8bv-v')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_prime_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
