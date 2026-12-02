
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import search as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RT~fk83@+W;7DVlgAToLZFTx3Y^A0}rx}2c5kSwza`P;G`efZ4KH2dX$;rv@w)mJ#LF8_WWE--;K)*u0l0VII2xxgu@J|?XzGzq3CwIG4Du>%QU>_Gw;*SCf`v=I={S~PTp`u3#?Y*n|PwA_LPTcuxTf$0NG@uk5wL&V$UcT|mjqy8s9!gaahHqg+B0gNz3=@q06NIQ^XYW5(32jd$^PaqvYdIsqoq?e?}oTQ_@ShbaQvQhfmtbVxF4~E;Vt<c&GA3TN_J+A7KYn5uYrckvp2xv#??AaLBT%lHG+<fE$V}RiTg?mt1HBZx4SrB>D?7LY?2D!fAB~GfJO`<m<)+KN1k_h()T%?h)aO)LYzu46yz(H|sHK4)==UP6uaAZZwSJ)x!5#A6E2=55T^px+R;v^aAim5sA*az;29wwAyXHf+n6sJM0p3&n-luBnm(;ZNA2Xu|!+gG}Ti(2HEz}x*+Ee$FRO>#o^0=rg-?$Z@5Ql}^I8qZlYcXE3m#_-#y6taaK;VC#fNKA_81Z#C#&Z6I`LRg$OB`J2s3$b>VtTB4Llr?CkQz;YAoHg~&cd(@c4cj5UVQlQiAfe+ysa&U%ys=(z8PYe`{3X!23|LWSS{qJa(GU_RQRvkLUbI|p?Z!ZV!=HEm*{4iqFI&!D5MOQ_5*?4+eT$4(h<lvQsi+S<MX5e!Z%g7>>ZQH1Dx7y#ljwm#J)_;qoa#$U$~bXIri~)YH3^O2*_)wY==2VSs#kOcB?{v#aeaRPIC%+;AjaBGov~$>y-6>I4Ii(@*|T3B#San7$B6JZckNp-X87^4Ip!6C*!Q?cykaA+L2<<umHquAS0KcOYM{;-6nT49>}g66akk9GBBV)hKxh5{c^Cqs')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_search(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
