
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import left_rotate as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rkyG|=H5cS4kLkx*lC>v3L6d@!)O0f+RLbpJ-SW(_0k#31ZwGvgnAWeEcfltYQ&``2}K|Gen<2f`F=j`~*nTNgm`DTo{v!8>*PhWXMtEYo$BkT@lWBuw@!mr+VxI4EA-i*C*8t#h-_s5dtD8ieOgfH3qTf)Yhp?_8jnEoWg@Pv((@SM#Mya^rvT*p-&asnae3{NFo#b^CL@UG*EVaLgz0|}HWz|^@9;3kp<q(fV7By6(^<ZuP0N&|5U+zyg=oTZb!ELry+(y8MrSK^>Mlx0JsQ3$x<Emxpq5*>1Hf|uY;O>002h1>#(H{G_-bJD<^RP6m!Xqc3gz)ebCK*=0>>6qy+bf<w{&Y4LTwjaeUeb&q8Xu7S{N-T7KlBvwoA(fAygmnLr@HCpv9BU<1!F{1&8v6$zA>C#uvK(`kXOLwbR}8PY4etO4fn!ZVhvWj3kZv>3-hpJKy=y3J#oRN1OCp(R5(k~P%xxi^Kyt0Ur=Z)#EuATKF9S&>;4&SOfgXrJa;nn_A&(NgTIG66PD7rVRh!?}WePFVa0uaa4Se`+0oO{HBCEaYxXR%W@=PC!_3r~f*Wnk8ODN<*Un|_e+?xX6JB*&)3%G6b%{B=e>NMy?Wrv|m!fv%N2g3LU%x_+oNJQiN6A$kQ{;!n;_*uZaM6%SiSi=Y|c?4w-+tn{$6l+Lhm&WBpd+)&8@wjBKgk?0H*=rJh`?Wvv&{Z!')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_left_rotate(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
