
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_min_diff as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~di&2rN)5DwTl;70Z|e<o01G9}D(IOGjDf?uL1E}VViS^ETf3%V+mD_OhVmDFA~u`Pf3R^Mv1tK9urEEYG#-D~)$^sD<1{RT_{W&>so<^ZO;Hv^3P`S?buOSlI{!;RrBm^v`-Gu$(vTQKkJxcce1m2Tnb3LZ3I6kLv=hS~|t9?TV(3wW>uv!49!YPhry08f8{ZyN`107AnK41f-u0B<<BcvUK%V)ENQzNQ!R{5lE0D=|Nn4-bXfG4YuG>JMQ&m837+(~2UgzeI_gMDi4v$!m!+O$^C7Wf&_jIdYCf<ZvcYe@mUjD$67)%;{uN0(kl>DM~1PT|S4%w5z4qUr~;r`5h%e$VgwPzK1OOnl}o})p4aH$KP4ZkC9#*LXXKJ79}k+Zn}tL_JG!v+kkp2#SD3tmD1RsWNh@b(&oX*g1*2WrRnsFR!cuDN_={~@JVv@=mPV%7YB_fvJdt$evcP|)-2HIJ+GOML^S7|Ener6oZ>YGPj_N@yt=N5WBQ#8M|m?4^88npnM~%l7W3-^qU32-XerR@LF8{`@A3Glhdsc&5xEi2%g+nyD5u*8yiqcGxzrfbo%J%MjPG4MZUsPBJmZWX=jXJak0yB_(Sh#qlP_#EFu8d9G=6Da^mbkpG;)f7zi90}s+FfVkW>KrqaDYs@XCO{f`&I*WKo5Jid=|A9`Ve(c~ZDJ$F%2;5$Ats(2VI&-cT~m*OnN+5ME?)CvTw9982>nU4N4sRCG7ZbKc2lE;<ZvN%E7oeT*dIWd?bh(US8Q>UBMmMPL%++q5QPJ1H!`oi#nv{fz~kZwv4oM#p3&*8IS9|29r@G*Kv*A6hbb4OU{UOeEUhr112@7A1;)9#3>$vbOg!_XhesCJJ{Fy<(PjS_Sl_Pb$&lK*nx*EfM(`fQtXOPvQKQ%t+)O!gwjy(_=Q}Hc74JU;AyEA}1AD>*6I>WVNeN%KtcL3y|0V{@-!7E>rp8a%eioH*(~)r|tT!i<hTer&nkzq&tbGaogcWlfnB3-2A3Q')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_min_diff(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
