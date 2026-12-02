
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_total_number_of_sequences as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|HdJx;?=5QH5ElkgL;VuB)z8blhzPhlx?6$vS{L2lDP5m^+Z=K`F88aM+r;_n1VIl+?<XCV8K7eCL0W@CLG&s)!~Gs`{C+po|3`HxwZvNSK#`n;SLIFMqmmdiMlB0_Us#uxIuz4FTVNU%6fKAR=HC8a6%Hp=QZAq`PK-|s1&wzW9wS5-e<@BZP#0-NuW+BRXaV>0bXX#ozjI5^gVI0W3Keg6t=-#fJ`MsI5piF*5?g#7}OPHf&^4X=`5P(0_VG1vx=s;%cbIMNsqLxN_Fn{>Fzf=)u7cdU6~f`|h?odYR7ip@Ijn~&JM!^^Mmp|$u9Mm(yPuFu_VwG+t1yl`)yd)p&Zz$wRx=H(oDtPP&ks_TQZjCdw}KH`-3?f=s^9vSmx>uZ6vHw#u1)aFA-2I`R({G`yk!%YT!*#bV|k&ej0J)XCCn@c_&OmLtD^TwfBA%1|?d&p;rf4xJVptT(XuJcYp+PAUc<$zCkgOSFFW56Bk@dmTv-sJISv$9p_9dm5g?+S3j)d`>ckS|;E&-$Qui@#;gP5Qdz_(>toc(57wPPn?u7b4Ym96Z){LNzW#&ea*8PQW{9yWT$%xmUa')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_total_number_of_sequences(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
