
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import toggle_middle_bits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UHM{g5R6otn#b{v`vVoedEh2BX65(p6>(L_jZ4q`D<fG{jsc*QS(B_grYVT(YbcYZ{6?B*YUEAu6oId43XPwb<6&#mv-OB0r5H8@ML;Ge$=NCnVYWmW@gm01I<Q>GorD03NjAdFk7R5EVxuI)e5_A6$&A2!88ui#~Q8^vop5kMug@|Rrs2+tD_wWl8iFqGG5$pB(;VFn)tkn0fU4Dmlpe0KnwS+$u#xnGsb)L}^-okqs)DOA6zYCozoqT1y<>QO?`(asFvF)bcG;B8f}Suz{Y%uW;elSa;AGiYQ_Uo7d1Z=<|Nd+z*eu)XrO9JJmE?T-U{HIqKFo$rWDt!z%M`pDGg$*wOS@hh2rPOaY*e#2VT989k=?eyZK_9BbTh}ig7fC;H&xxr?ahpBB!Cvglg`bC;WGi$phYrh%T9`!4jeu-MY7GQ^-tyW;0GEKlP&3l1ryQ96$o6+L6(T)Q9jqPM(oOnd3`qZ1lPKAEGbZ$=1QV}Ivcke22U!%1$w=X)kBB#UF({UD?cWToD^Ie${qGxq(CxG1=>l|M1#cO%pW8vmkjLmm@&|K7tI#76{H&`REQ)e>*q?H*4Mm3XWbiQf+O)x)I`6SQ~-Jj}ZSZ`jHDbwnYIrn7knObCDdh`TM!lacMrT%AHe<NA`&@5RgzfNmAkIh@Ht-u~6bPtArTiT=bz-DEx0e4lon|u~Dp8~s*kX`Yw1NT(t2(V9?0pPYW2Z6&H>jG80(kd>(ypC><9d1w2*dF6rs5dVSIW?D1eW|J#{x;`VS2I8F3Gi4me$M>5^u8Me#<b1@z#;W|f!9s-x&ho#n;`w*izFrYW)8@TjYk7KTN!>ec=|iSO*6kqo!=PDQ~f4E#|e8{GEZcldB<hm9*KJ6TH^*_3(Q|CH0UD')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_toggle_middle_bits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
