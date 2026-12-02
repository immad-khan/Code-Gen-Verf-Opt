
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import eulerian_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|GyF;c@Y5OgHtIA}(blA)ld!4-uI8VZkkOchtDaL1(LNBn`FSEQj;%P>PrB+%j0p50uM_1@mDPR{YED2i)+RHqNGLs^AVo=W!zAHt7Ad}b!FKMQdDb~%NM0Gm`uL{kCSE17N5H-aN#fo)`M%jR+zwXLjeQ%Vl=0o*sTjSO2lT?~(KNi7w?$mU9%jp1p<TwBR(voI3jnhoG=Jd--5^!H$}mf2`fi|no!nrAel!e#>ZyxE6yIyCZ15jOIuCbf(=t2`_P;q3Urv~Z9!F;pJIuM<2zZ}O4oyG_r=*D}{ec1<mqQbEc_W*bqv>x8?84jRgG3o+>U_$YMH(pILS{eL<p;)wme&7IUayYF~24Hy24(3ne_!l;?I)PYDT!xYTFz{m)H0~-yNGHm4=>gaOmyU979hq8e<0~IE+qsw*iS!M7J*lIx}?(pL+_l-y8XynxQZ$M-ZvJ)q>t!%KA;UTSm+_w34W_+WFmf2eNT@lQ-Q_I>_g2%6Q&aUJ*R*n-}9v}{0`(_~y8g$h12u>Vm4`~<vYOjj!2gB<?K>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_eulerian_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
