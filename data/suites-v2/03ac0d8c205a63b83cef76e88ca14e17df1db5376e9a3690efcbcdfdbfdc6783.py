
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import kth_element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJJ8u&~5We8Y5sXA)Y@Z=M8wAo3TL_8NNI;Q-3ei~<5MGi+cS^wzKok^|R21-A_!(&-aQ_0&oObtiXJ&V8nu)VFvpbJ(9=m7nlO#E8on2V}dEQx*>N1cP5d1d<auo=$l<?tL@wZ`lAIKQUMIf2tDtk><+-ncW5Xdzkw}HSOWgo~s;eP|<HIP?8PJp}wRumc&{`)}g0GR?A0J#KY2l%hM{HwofJy(C$q&kORzk&Q}DgAE}{)dmRB&!=g(q#4h(@s)7{kdM-E0q4Xn*3dLVtD{$0wf1A)oU}N6bgaXB{-=ZX`xKnTU(xOCRBBayEq|p$cXnb#`j3;kAXbY)-7xk(Ym>d7UR7Yc&{?vyX&eaMhDmG5Z!Y_B-_*{j!QNFK=L+z(EHk8Kubh09C^SnWx&u^Yu*q!Hc>EeJ}@=~!82xjP=vt42?b9QLo{*`hafVDt8vC5u0vdCyus<nBLZQE=&Ar`D-nAS2w?G>2*6;l93korTRk~7Q1VgKNrK-w><t+#1p#aL2Qn;7rlYqj&Ya_>&@Kau+=~rbjUp;wu}uWdwaQNjl1&&QDo#|r#+D?(*$C+dz~(?6rD$evBq*9PisqWtAR(^a<@z|2Le_D1PiYikOwngs8`e|5wi9m=@sxqAL2D4G&^!=i>^KoONjP{()mIw3>V@7_L>kG980%8SvOyEB<2fT9^;gfhImyX-+Uoon8`n>}_91<>W*@@LidByfuJPGepOjI@h0BO>uSv8P?*nd>?eOYBrbKknMk{^CTPMcJ(@PqP7B=<{cmVEdOCkz$#=F%~nTz_64?PFUz7`USo>(cDw$PH-QEUdjj<5)NsFA0Okb`w+m5c8<w1*fZUuQCPG-CiQ6jN@D^u@>AExB<95r0Y?jEBs_*7=gUYnu~l^J0>sO|Hrxq5^Uf9}xdFVySVmj5=6ELZLn|@f0sr<lY-ok%n5F9%sr@@D*UAOHZNJ{$n`qkUjj<>Li3n6C@7M6UKFVI<y~j-r7$0-QE0GoR(UXnuQaUoDWT#5fZv!M3JUh8Af;gV&XXNbK=&yj5(dV-3SS3=VE=Q@x7wVm5&2=<}V~-A0-`U>Z=6G#fG5dFg@01ZZQ8FOy`!H!YNTm;T7*zbWRk91zNZ4&;;HKzIuEm>L|RA#a;s2YR!HQz?+8u*+zKg;Zlu`LfGAy{#;}98?gQZw)6ZQ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_kth_element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
