
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@sPis>_5Z@%CL4z@BL$Q7U)1;nyQ3AezdafcA6hx?^@1pQ-Vl6#*lpKnRUZfWfB51UJ0B<#gUJEuNczj<%d^7uYXJ=<#4wEvI`OUxI%y#zJ7}IOa>cv-n97MYi4-J0ilk3iOAH*APN><5q1jJGDYLaOI#0@fCB~uH;X);|P)3ZXPKWpA}%A3-DA=A|&VqTbySI-)S7}ph#3=tdf*O}1c>!UxH)4BaS$4ZaID25*XTj7<p1Q>dtEmUV+7pS6+zE61bB_-T3Wr<3{CD`W2_UnU@H$kpJ!aueMtYui7FokYWJPI(~`?vgw0HH5RJsnq+?D9!HX#m0;D!RN_k34L`dh>T(nTp3WR$Kg?xQ289>Ruc+Ux~tAj1m<dwnuuRI1d>bNqX3bfhKOSTn+wm23EaOa_aW-ll>7RX9W;$0as%;Cq&M9&T<rB>OWmLh?oJS;b1UFIfMKhh?_>c3@03yI1sc)w$3uILqHGsctVN=bNCK*K-Z-S+Z0^7fS6yv>$7MhT$kX)Y`=;&X}6}FO?v|5CN23KSd5;dS_$+b;k=bB{~aB^X0$GIVpLd%ew45d6)d~rry#dUtbK;V9mc=Ls`GVf`uV85V4DIHu1zq-w`7{C7r`#;k_eB7Vo&@UDeYc@q<QVbh~rOvR@>`5w8CEmlRN&))u6Eb(3iIIj_~m+xb=L0Y3pxv?)PfiR(a0x%5NF<AWhWQ3~xD#5`W0o#=5aRe{T3I6D$D2uZcd5tG5;jdX`@1fYPv<Rf82ziJhKQ;{}zZLCw%;<Zl_4Y;rf^?SQVrnAd^H>UBt#*!^mXUSW*jQU|+%RG{#oY2wP1FB%>mF_V15jY=jwaR1=Q=CmE{#U(|oisLlZpGe#j`NXfeKr(#SrDr|<1Ab-zw*')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
