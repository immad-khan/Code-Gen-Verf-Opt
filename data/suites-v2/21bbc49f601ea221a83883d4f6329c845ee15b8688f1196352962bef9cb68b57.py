
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_bit_set_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UFM@}436h(`igUHy($P%%k$+?}dp@9jp$r&bmkU-Rc0Z1@m1xTK-1dz<!tN?F;6?`+a4K^6seUYkk{odqu>*&4vU-<Q}jpI1A3D<G4ADbQ%H$Em|j}$;&5pk0|@ra3DorX;G=4;3&&bJsj`%WYd<eW%2?EQ;G{HS=9_XO`J^0v*85ZBlQ>EVhJ<Z0$n)tHEwFBD^2&{;nF{FSGhBxGH%^8;cYDCXJXKOfr-lFL)fmBcoJyk^p>V(K9c>{I25AJYbT$D|$do=F|D8kx*O4wwWG)5hctNPx*4WS=LNtfm@NeZ2(<GMNWyVV@K==X=cgp647;^(;URnbgWoO{%<OwnO=JsSPedj@Tzn-Z8s`tT1PdgLE@l1{r12siv_4*<>=Ke8$wo{-}ExRL-N)$E2%itU|UpYeJr7YvkQ98S0DsE%#+hATQWw9X=aOiXr7ps@44|a>NT{BXaWQPJZup4KWLx^-+;h$V(>Ea$jzuI(<^@bV}WXPpZ@BSK^pSA7q=!2xN!*x>fJt2ib+mRNr7fVm`AoigQnx3`^qfdg8|ns<VEnITs>kkF)d}H6ZITKUH6qa_{Dcyy138O|@5%GPy64CEpfXp(@Oiy_;+`)f~iJ^2Cn)o&E!Dj<%`')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_bit_set_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
