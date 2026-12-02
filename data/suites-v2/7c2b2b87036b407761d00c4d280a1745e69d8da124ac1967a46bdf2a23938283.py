
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tetrahedral_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${t3eN4=890&04b(LqGJV#0j=iwjnP#(IIPB=MSN^*|Q!^W)qL9_nIA2v2ak=<s~*;+C!%vxeNV-{wbVRDuqN*zNUB1De$eZRkd)F0RFwfFD+``qXEy`68X5W=YU=>q@!A%T}I;@@AP*<_I#3KdprFKRlqFB`T|`$4rlsJ;8@wj?Q*ZV9}TSN6x1-d*e)0L?9+_JMj_)PbC6FSR$PcTmHirhQZc8xBwxOSKiWQ3oNLdI-8x*`TtkB~rb{Pt>JSHJ_qZWQ#vjBhh>K0yPa9_LUkAtuLZ3lbW0Mg*q77x?|K-=;@Et(a=lhsAHhci`+x7=;<WQf*yTNoehm?WJ8eX>4fUp8%t$Y7^n$SP1j#gmrE^tr0h(YH=a5KYH(AdptfqNjtxBL{zbT(;{&sHOxD>!or#8UA9Xz%x^!k}y43U94`yfJ?3`?%PC)O&Thv7KR%=unvZd`*3pDCIbq?-U{E`}vY{FA&G*3wlbs}{8ZR&Wa^(J+d)aXcMXDhME<nPo7G`P=D=i(FZenp)pRm*uzosWjhCTbiS8g5X>B3o2TU5)JBpVSpnkL>tHU4U$UE7b^%sH4W>ZhO2`Cua!aDH#PlSjp@-Xx24q2A*c^FKUWZXX`s^CMK)uq;8P9KTgjX79xB3Ewg4kO;-zbC?=~sL5+bnU7?!zgx*jc&^+bavPNos#cyVladt}l)JbS)yhGiHd9Ny;%_Y^-9!wpE22Uv)axg=NlFh=_EB-LM7F)0CqE1F{%{}TSsqW(;>=nog<u^84s+KL7O+wb*%-)gEXXVu4(2i5oDbVu!)aiKg+7s$Jsrk*y3?tBBD`R#uwv!mj>@;Lc9y2>N@Y3@CZf75uEPny356Eo')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tetrahedral_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
