
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_distinct as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#oNlwEs6m<rtNf&9#xIrKxQK@^jNUXB2lnZc$+=0Vz12_XWpzP5XhY0zJ;vum!*h$&EsQ&Y4_xMN%*?UI^KLOwed<2RRl#sg!UI}U1F#7y3NA4WCGe)L>Wbk@;-UN21(#C(UYwaOI)YSni1f&8|VXYD#3!xO(MZe`dM%W-E2wO?bSP9YGmQgm0n=%a^(;6~MlO>eV{oK9&9^P-G=SdMxk!m-~m-CV_c}@(tEIc&M!$(mR@LfXIW~}tz^f6u<B$ZlccC0Y(JPUJ+hZuEjx<HykyIh;OE_4h$H59l<_{1K-Mo2TO$+Gatc#zG^owv;`xH2XQPwz;1|8@eiE}K4uOYK748oWB$th7QM8d9oLW3era7sI4Dqj?fMf_XQ$VY39cD(eY;xi&6s&HPd<4AG^XL~;3HrX2WXSM*Al&I%Nd2+n=B*m_Vtkf_{aE>S$Tbz~|yqI(m~wO5DJOjWTAT`F@g!G9aiL^2#`bI~aw{}Z7rv&$PyUDw2{q$9`Yx@J6CCSzi8o$N>2?7cSqT0_i0Su<s${{bh&=*0')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_distinct(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
