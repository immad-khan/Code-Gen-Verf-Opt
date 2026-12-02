
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Average_Of_Cube as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sNTS${(7{@=`oSXA7m4eDjEl(8`<&jdSmUw4m2Q{l{rfx+SUP+M6!-W@75=kb3LN^7bQW6PL(=<XPIw)Oun$E-KaVmjzV`A^~{9mYDe1jkV{hsH0-sj!0MNyP!)v(9rmuuVRqeR*I1R67lsz9SaJwV+lOud;p%aAQ1S{v%0O4RIB{iQK4MqV;?>DUl*69z9-%LmmmH5M^7&j@e&T&v_QrmUvg0D7HhhgPB*_L|P3+BKr4I6q`PIcv>857VNDyx<1(V0H<b*0?5hre}k#9EMquwSVZ743mO(u4hYhLeQ$*B+2W;-uAofJ@?O<neF1&?!E}=*S<K(YIHR&vP!Z+sy`-ZTlcRP7}PkkL>L?*+wjaHRg2_o`DbM3MArAQcPpw*2^yAHDH#gLpuOb-YGAM7A$!ZD&ZLcwB5JjKK@SU}+RW<&^x%r7tnv9*WEVyD_xCI*>yK*pQLTiiZ3CNUUJ`~M8^x003T3+-I%G$w+8Kv5^$7MR44_&7_fS(0YT|629)_!&ed`T+nW!@eJ-GZh`?MDG{qO%s8E%!lee<*rO`*~o=To*kQ;RoV7Flb2g_JF%>{OO7vTl)Gzg;iw&I;YY{uaq_kPOW~zhOH2x!;J7pa*zM44**5neOPvK8%QJWAg*j2_0f@_8<&lyipf=K}&h+6#+1Wa<%3jWK)S6GFL#&L~E2l7!LEv+lG*hBiinEfLe$))<}kUeha^8WJ8#$yFp`lzN3?%3EV^M4Cp1Irb;hV+lSqGk8B>%NAEPq#&EU431oxWu<-_TFHbVE3p9~vNa-x-9yZ+R1kEL?RiqvQIa~My*%MrC(FK}DG;{kZsF4koZqO8_)@9ISqHf(1=t-h><2+~*Pp4@CbT@ljIzV@Ezg4e5b9hTmd*Y2Ra`u55^ajzR`XJoGRdFv0!h5A#n9lp)l;&`rXz39ZvO6)IcHFl$;mx@>EP0P}XG3;)PZ6!_Spz+``Iy~0dE2-#;}60h<{t')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Average_Of_Cube(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
