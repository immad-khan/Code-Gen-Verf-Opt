
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import cube_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`g@TSydf6vjt)bJtZ{qbxPE&C=Ahbg|UZw6wO(3t^b%mX}h?Nlh|D%rJ`zBkC>a@(@AUixELjK|*BYLnT2_(B15^+C`%Wi=v!wne)xdEc@GYzVAC{{xkbRRTL%3^deyT!xyMsJkuAqPE6Am)e&GIW)PEs)PqDNh3Z88JpFUC*4k5iEw#|1^D>{+pzZc4hHt7*@A0I$noFfe9n*Pl-Fasv`6ux>^t(M@xUUXrEH^@g?9zzmY!*p_My#*<B(ZNXx(=jqstu@_d=My(A9cqeb8=ob9e1Mg=6#!xT8${4a*`#`kI$g~I&}59MBnGu$k6a4Nj{Pflrh7&p1~0}(o)N9e9*ZyIXz?r`KZ*pBD^W&?}gVqcE)p-joObrJqt`i)+70|OOl}tXQC&(h&8*ByfHCM$XaZ`5zgcza(_Fklvq0Mf!f3C?A?T^PahP0^_@(&;cmrT_7)&pdnY#*kFA#FaL?OO^Ve$?(g??x%$Y*+{Aniwgycf!!V@9tTRnqfopRZkAr5IXopjs*$B^6NsD6=cCx)gsvbV;6PR4?z@(o=SyOouTkf$ku&&yXijjpJ!R#sNxUIg}$c+so;BT<pLd5{~Z0?Ce%B)+{G=^fr`7m|&+TD!TW7?6c?IQvrUc6}j9A#}|BJT2A8bLj}Z645nh3#a=gPkooo-NEEJaC~%*8MdMK=VsPq`p@tp)+AsjK?O`z1f64Vm})-A{#mT4fX?8bAR%k8rK7i~9F19Qc6Jp*Cpy9`WHoB48rbE)eYeK3D+^u|8LWvy=Fw2rtO7Yz!kUGComkc^K*FebB+Jls?<h$u@-#$~EXO^%dWIwgQ(WmF35IeW-`H)T$ed{SCn$l}(_)!jeJxLJ$n$*)?@<%<z2iJx8PIoy@rnB`&qDsl?8EG}z&Fz1>x5cv3rQ+Av*jX5GG;tkM-mC0KQ@ve<PS3_&%mxM2GR^K$MJ9><w(A(U(Sj8O5Sx9-KD>Hey}mefZ<<nf-_#OKfxJSBJI>K`fdfeQ%#qb@>WUzk@15rN!rEJ?N!|W0g4c-4g')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_cube_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
