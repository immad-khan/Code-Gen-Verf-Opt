
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_series as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UF%S%*o9L29rPGo^vS=K@#1PfZ33wx;J12cL{lt>E;3$Ik*(4rurg)28ri!{qDLW2H*pa+(%Ds_C0Gm~TnLEWVwR`!_gx$v`d=Pc$sGoLx%^E<!q?{{bRl4V&t1G5?Ko8!K$aHd=83<;vFW0H+h$Yc%57AC(^sg%#h?h_KK&ao~A+)vxipKbg0pGVzlH%^cnN_ai@jzJTeByvC9|D?a;r>y@&$g+?sld&q;P8sWbD({PbYDdt#kVQ`8NW5c;$OK5<G?7t|_Hpt#3S1B*;;mK0YayPqic^okr)!K77NhtycV(}`=o*L;sWiK{Y8&{3CZSyB<h|l{C!IL?DA$;zMDtgCDolp??KPCa*@V)`%5tL|$|z;!A6aE1%4H_FDozuVEKDq$$#2Q_UC0zB^Cd>)m8`xQCBkF_N(=i;!zVgJWWU+nqvj$$i+zT7R^~I0!Qok)9Qq~gCn2vTZ2?LjYu>|oaFobili@;PkSBlGlk-zhZItJVZ*bZ{NiyTz#srZ$(JV>YM&OsLi5&C(YUl~FYgQ&!f0HxpG5lc1l1;ov)*TY^KuE1|du;dfOits+2qm=3jB?kRue|O@*<BvW30~zLrj#5ZO)g43Ywk(5`E(Lqi>@cENk~^x@*D?l<=Mvd9HlD<CB&L;>55}tktB5;0v@2d<QxFW<=b^zd=l`v{(;Ct(R`L^Tmint|GFh0U76JNM!K#7mvX`ekmo#~x5%?NOq$)^zR1}r_pVrgx?ac(PXV{^J+JT%mb#p+C{KB(u@#?xLhktS')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_series(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
