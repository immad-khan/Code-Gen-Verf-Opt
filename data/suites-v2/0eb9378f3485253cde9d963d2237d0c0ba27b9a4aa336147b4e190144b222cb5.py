
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import closest_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&~M{8A46h@!M0vZP*&J+YejU7AoiLng?lh`5PY$Falpd-f){ROrp{t3&(5?hL3*O#Uy>ea-Vy*%%_;A6eX4q5m6_P5Wz=e}~3N~MOn^0@p@HkC3ZFOC1nWXdFy`n;s^Cci3`O8m@Am6RwIk>*q{M`N01|L<IwYEu6|ri&DY?5{e;OHyB$lp(K7`XFVKen_7QhN4+DeHmq`(qk0OCu!1bG)t@*K+|u{95joqVcdA`^g+mg2{G}}^Bkb;_kIr2eu4KhlQP4a0(<KjFD=!atCOtTPG`7yW-<gBG`R!mG<gjfGT}PJ4-=ZkQxk&YmI;RV?z7i1^K#GJh30`Z6VPn%Nq11T+ck!3)LD!YPuyoBeKy<Gji$@*bS}b0&RRuTX;%-fZf7xW+;^X1!i9G6IPQ6#wUjk}%X=UVb`9ft>#R1&B@-@FWF|b0izdC09;fdlaI3R0#06^(q474N9Zj1xtI_PT<{_G1r!!o9Fd-(+dt*(MquvHTOKF=svxs=(KKxT$&#J41q5SP+hrz8T>mYkgwoq#B2Cpja`lK5vzK6wCj&GjlI^>#NT<$c>=i&ut`%F$lTHJYrKEv*F1mSVJc7s>g#fsy-U7HY|w1!V29(!iSjjMJwQ=07Jaa{49kD-}w4WD}4bmz~IF%y;*U)|>{edf7O2by+k66K8F7Z*33u#4chVb>{y>#cc*X2kPw1>>9vtBFS@mmwV{93cAw`3EO=(z*')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_closest_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
