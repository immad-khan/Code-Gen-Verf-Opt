
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_Even as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&~M^3|F5QUu>BsLU*Aix2DEI0s|wIv|zBGHT3S=`8UZa@v~0?8Uy+0bDi^cpb!2}s2AZ5%yMdGF0+oS(5QD{1Frr62iyxb8oSmmcXdvUSXRGscu--g#(D6l)H2%*y#rgjxcfX|lc(p|eoey&IM3M(;0lRywK<vzq4{oiCv;qdR+o*p~Js6M6#P74&Um0@pew<Cs+ebze|+3ica~WD;Fop?VW&16pD^&2R$t9bG45*zhR$UeNOcD6V%ZBbd^s-h&LIX9C-|q4ODzp1`*P6kyZKs9Qj05wm`T_Y}PM0d>I95_;|eEuv>X?k5TF^U!&Vx+$;^0rjG1J9<9g-|8T<4j%Tvz7BK<bilo1n*(4NgqAgEsfUM7)Kx**9O`Ni+lQ7}%&Z#htMG7)tMb9n4TgL4Y=i1)WH#xqn$&{50{75`*b(lpQD1=cfS~}lt@w%-;ja>xbBDTyKZYMk2jgl')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_Even(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
