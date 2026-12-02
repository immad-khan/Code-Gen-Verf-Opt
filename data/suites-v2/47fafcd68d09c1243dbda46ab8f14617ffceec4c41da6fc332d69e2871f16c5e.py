
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import iscube as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sP%TE(g6vn4Bor0L?!i|E@jfz?q0u^Z@jfuE0QF$tBgK?6sOnmVW^q(+c>E1+*#`rFZ3%c?V1uSvni>uMN6m2`sAmM($#1bH1zH`3wopaB<Y3aJ-IE`K@5&bjqpPr5-bjDR=V$`wB`HD;!eQaJW@^a8z3GOyDS1AhSJ&7bT4m8&&3MNvjQb;NHOMRLKco~7ptgFZY`lKpB0VsE1wL}&k{giqaFtdH=b|O--sG3l2##PiFRgk=>g4NuM3PV7xK=r8pL{)-!sJEcb%z5N}1a}GCZ*=q&k!|qu2a(gL{u$gX&||oM1#Um4^cI>WMJ5B+ZxHzbuCs`I32qZQT8GGro~9WFHv`upB2Pjyjl9>$dxkBzh{zZ4nFKe7Zg*5v^LSFZCLi~qs5|cz$FqVm1CtirJpI1SsvNz#<+*e_rS*=1>jX*^HL?*tw^h_j*fKC_xn^G{=%M#7Iv2iY!7aGnsr3vaPw13P3S3pam>O^odG1r=S&O!#zj;LN0_S2bM=-NKIK!J9Jb>nXpfoCM1**cQ!DiK=KM&6O;bjn!U2wg}$IZcMmVxe}`U>2YPE`1c{wnC<8@O(GxdX0@yt{m_b(2jMTv8`ty5Q^v_N*6ET93$Sbh{he+Oph$e7u9<Xn5#wQ|?rHq_1u{E+4<h|7C*q1$7+#j>&FDIab5}r@r`8V?E^KH{4nJ)XJtMiZV4b3g10=VOnrkui!k#fG$I&8!8#7Y(``&cFR>~!4I672iF^+@*O8}7S0X=okLy{_1ui^@-@6g{Qk6IQROe<W2fB')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_iscube(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
