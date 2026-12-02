
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_divisors as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`(z$4(nj6aY{Ip@rUi?+8Lo0Mksf=+%f$gv5f`BDVY!HRNBA*z*@yNZ>h}86DlCd*6GnH<3uBC*w6O`FsDF{3POEx=eoJ-?}B1Ml79J2FgZxs03A^CNzPzP(fHhY`!QpS#W>#7ENX5Q`d|tQ8oGz-ZqiiyM|L}p=J|pqf)eiDo_r}LhC4(S%y$6Cv?Y|4AW&CHKH~&f}$uBwKL03Siu9cbWpd8{-828noHh!D)yVqQB;e@=rSAba_yULK*emdMr;5TqCr%S`cV;@MtkT89ithPK=tSsnniV-(oFc2f=BMJle$&3f=*D3H}OQzeKNb4Wtv&0cm;>louO{J%u{zj<|LVuWX8#yLVeUdv(X~41$r(KixN90_AlHsSR}KD%oj5MGs^-~_oBb(0-d5|H20|ws%J>G')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_divisors(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
