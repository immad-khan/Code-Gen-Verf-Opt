
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import last_Digit as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${Tb%T7~K6ulLM5);CJNPre8h^Ca6l!ssy=%8QV#HgS!+Jw;^Fk!&Q@R%cngaPme1jhV;JD?ysP`Gfs`zCGnS-XSXbag-0+Gm}6&zFNB$k&~x;xAs4P#1?v6=|37SR-8$0)<dt<Qz9DBy6gNDzefL2e<C#_KU0Yxl%{K`d@l39nu=<jghcf&wX%l&LfT7$4Kb0{VH>xDC9k-)US%iiF#y)M#7G2sC9HQ!$bNdr&afPA?zDa?SoPqw&)IDq(iSp76j29cwR!iMm|f9r}izfr5j;e&`7sv^w{PiR8+vu^i%qHoEIg>L*C&Y_!A<DBwtqvoxvZCic>Q^gVU)iLZv?(I%YtsbWTFf=bRNpS0!f`f6BG9^Vp7?Q;2ZqJY)9xQrLQXxO0FcEqp~gsEB@HRl@dOJ59SkA>lLmhP$OLbT~bW;9k+TgPX!{aBsBfz-j!-<m^d~c0OGRqB--R@yxXG-mKZxwdtJ2ozpJPqFb!u&H$bu^aph%1%B02<EtUeNlq%IedX=^(rkDFHS(O<Odjt}m^Sxo3Kj8d<VOF@DYO~q9GaX-!>4REGivx0kuxtDpB$slX#=12bYxEa!Z?{t)tT`?CPEJk8xQ<8eg2wzbYR{TA5a&M8J~=xx9PiihM&~D@gI<P)Y|')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_last_Digit(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
