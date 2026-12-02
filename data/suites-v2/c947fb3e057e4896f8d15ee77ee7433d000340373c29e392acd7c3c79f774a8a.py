
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import opposite_Signs as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|e*J5B>Z44n_6g)30z0HJ_>3yLHw<qAlw6q;NHiIxkH<O)!bD@3B_0(9)M_GEYbo1~d+>=}>W^Rwsh?3|m#L+F2gJS=V3b<1inMOfgg8cfY^zX6xgw1!>l%YGRTuE6B3A0}^c_1EuBpWNMDjqdb0x*NBDy>Hy@<3~1iU%kmQ)8^^>u9?5wd|KCv<M0n-WD}gkrLvAgaMQ7+4h(4_O!>l6S)g;g?9Nd{R@p&5xtnk)+=(TI2I(c)2#19RgK*?E(6^w8HUUV68u8mLw5cGD?xmWs_yL<gEh)m1FDec*7s`M%O?6r<Z8aIFrNEHSl)REAxL`@qIhPAfuUGUEq(x~QqjT*;a;93|p<b2(5Y9}M+q{-=&ASjm)hx(nxX@dY+m*U-#%hRgvbQLTAl#(0tka^igbql=A`3qEb1`fy<TcV7L~Z7}1a+Z~vX`WUgWY|{qA_htn4zq(o$8`t7VqgCBqs`55bpt{a-(u1b9t$WktB`|FC5sMfyvdY(U4Th#fK)1(92oG8~GfUE$vq%AY{tKOUb8utATXWb2HA$BpQ!V8vC^#`(n~fj|i=vxhRV%r(zEAe56$FXgxDrmwB7j^mu}>BS<{?V)-J8XL?i=^<6#LQc+UXTQw}3s9HR+WI>AqW@`eHiEBQ_R6hUfwo2s')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_opposite_Signs(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
