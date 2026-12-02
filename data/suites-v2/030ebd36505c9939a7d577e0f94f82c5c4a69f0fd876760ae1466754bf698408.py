
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import validate as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rhH&O#Z5S-JU%t;87P$fK}VoVA`;_$AD3<5&7-~oI~M0oFFQf2tXn-HtI0<=A|iB!GU(>>EWTUsEZtXp!*f9ljDnhyR@_Jk<-M>)s%rhPKdqFesCt)I*I6@GZOwN%K@8yfLthcPx8BPJNz$k0h5#<)Xgl`u6_R4DE+#e|qeqoPikp2`=BH>?BCWazl5uVcdPid83t{x$2T%G6LUxJALu1LOjVh)y;znegmB^sZDnqUr$|;n^kYcvw_DGF>t=)*~=s3ML#CS{Ihx+hv;-5vlI6Js1N|2RsKMxwPou$&$gkCCz>2IRv`nLU+xg@xqdu0F42dg5WKD7tNUhNW5BjpR+sc2cKp@E$~9Vz^4hA1wc9I_7mzlMMnpgG@e-+ji6rxr~%Lnpjtq!!uycjTpsvsfF>c?I{21>i9cZCF5!B_w)nlsw|JHH)edg6fTo20n`Lj0Eh(=smp-BN%I={ToVx*aKn7`eX+1*u>~{};0C56M-v')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_validate(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
