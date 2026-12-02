
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_max_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${Ta%Su8~6uo9vl=#dD8Z;{D6D+fQM)M$O(nEWkAOeX-j)MAvhP|_z^brpGg91mDsmEv9)0}j-5bn;JtP6{?*V$|BeQtV7)3h;T+Ms`=mta$e$RE>7VCGDR4)Gq&#0c&fBl1QaGG@lu+&cIk7;|=D&_s5@(q`Uu6bTbMGaayMqB-1X-xVcD@w@6&wau&ER7S2+&wZ>aA~mjIrS1;z86&~LhuYnoG;oaqRM^4uCpgSeRf<=gLoQR4g3;DaL0rI@8l+$WPkuE`aS1v_aPbPt0nkZ;P6>2;;9?S(Q_{JeXF4Y;BiGbfiXik;hT9!5i!10k3$yS-hhORhWr!fo`*Esw$#v+t3OgF6Gd}*Vf+`~_;Okm-Ay=r%$*W#eUvdNb`G(ERKpG7=6N2O?Ah8PUPZ(Zx1e{iJ4}mE|hD)k<xeRGMgRcm<m;vS(_HdNI!<C;v`3Dl~hdp$uOzY?R?++`E;9ZQXIm;2MigE9Y1WB$_f>}JmZWu{thwF3_v&(e`z(oOO5rBO*5tHD|EWti!90Y^>t{d2JH#qGg=;l>TNWKR9QwJsw`4oYX;FQ)YzQ_CVgZCj~qMWf4xOmSwxXYtYS+=J93qXLEas')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_max_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
