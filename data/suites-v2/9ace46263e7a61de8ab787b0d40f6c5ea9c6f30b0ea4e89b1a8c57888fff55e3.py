
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_undulating as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${t2$4&xK6vpvuG{Ii5yHqULd&O>Mp`wD=#ge$t#20Ym>$$dzV{geME`0zeM9lm-XEWsYoqO(?dm-3|#+YEHo#B2QB~JY&W~FrIGsa5EIdLEVwc{-JkvRB?e+NQo>HS}7A-z>oTTLI-^ifUk)bvJ8pVahPO`p?KC+a=F(*!L;jZj3~+m$-;MNKcodjzrj5>yJ6LCsJM@{4zT6?0qAQ4WnkCD4l4`%Ub<h>m>G@h&=6(a~zWztmpTilIEL>_crF%7qr79%vL=gSw$GruU<^4Gmyr7itx#?V;8H?L&i5CA1~({6gG$5jx^f71RlBKp|)XnuO}1d1wTxgVw$GlRV3ZILk0P3ZWe+2e;jU+AcJOl|!fnplqxxK&={TgEqytbS_RdjgEH6hq*JT%|W$d(x>|W^d;ukV4vBfegT}PWRC')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_undulating(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
