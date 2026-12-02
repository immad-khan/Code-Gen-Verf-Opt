
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_not_prime as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&}*-pYx5QYzwO;kYHT%eE`LU;h&0ri3>;L4rLlkmno031|QP<F*i0?c>Q_Ur%8%$e!5*-%OqtftGkng2_zx+J%Asjesp?Ff{UPW^66O6Dca=YBySw#ZUjJ?TVVyw^$v1bxaFy$5F;)P>W9EHOBLol~vJ4QCHo`k;OE_6F?-IbWegQGEvI7n}!hzCfEI?i<=6;&wqDI0qmLy{8bj1M<Kbfi}bjj8GvA=NOt7ISsTl;%v|alW5C0Q<0mhLo&{kp^ar0lf?F4Vc*X|m!Jsf0)NIfs-K~H23iT#W5{_5iX+Pey`Mm9K|4m4DC!k)>MhKAgefIZVG}((Lkl9y6yG+>?Lmb)&a#0DVf63_x&}Rf(&+XEnhm-K6%h9X?G6+I`7jBe+;ZcAHsC*vN!-HOhvvnU{HS0pv_Hi6Evf')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_not_prime(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
