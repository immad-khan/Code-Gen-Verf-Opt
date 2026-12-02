
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import mul_even_odd as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SBIhNZn3{@nL7s>C%dD0vrrBnI<xkTDDZh62QAs3i#IvrrrWN}352_QBu({Q8_K!Cvi0O*%{(=?yEmk-OIZ^vbs{nOm}<;gDxzwDO9wf<@E7cb}h)7MS22LZphZWC}p)9>N@ZZ23j`6X!d@g7gx9;;G#9sF|M79x88^>{qy-+pO8$xF>&V$opx0`4v1k6?EG=byqk|N5s(thC?ucOO9=_FrE=#qvk^H&}Axc0e~lNS-$l;+}13(#@S}%t@O^s#)PJ#$~kPLh^L5d`!7lb-FHbI#e%<3+BQ+9lTmcEVI;CC$JZL>@CBItQVYa6*=pgfYE596j1m1xQG(K+0cTKG7gkQZ+Kq@^i-;0ovheG)T{u5k{V?r3Y5yLCZmbuN~p0I>NAbE5RG=Fsky%{A86JmC6x#_QO#|X5P-09Ic~eo1NEN-3E9@=bKSvLQItyAqfn?uT>%K|N0Xv1`jHkUcco#HvC;y}lt!V1?r8@LNd6fEB-s|`KYk;<_o!H<M6>$9C7JbX1F9&@>87{SZDJWgwC2kQ4J-9K!ctk|q#4W5WTXK|wHuZ*S_G8Jt~E9^r>85^p003$)a;fYgp}%OI+_}}7$&X>V3>r&IxSgDgKswL^@HGlhA_AC(@h}%tZN2y`KG6ok92<l)>y3$xn<<l9I8Y=;*rXxlr`;iX_57Xl_!MVPEnUMXBpPgoErSihC*O8Z0U~LLg|EZ<GE1N+zXor@J!<vqHsza4EM*^)J-qR4~xiFlUzrsTBrkiYKD!rv1gT?;i&WsmF;m=l8~Xc)e(16MDZ!hF-G@_LBUMvBs32c<w|zeA1Mgp82gjsLB88DCNiR31%6MU^seH;D!o~{q$c{^($rW(K@iSfbP6xrba*ryqRedOhD~afHuA6;1n*9wT;AW5qy|3*P-l~SVDS%e^}5jjQ!u*kJT6fsR_Z#v+8tqQP4o@Y8$2`WMNo%3V*Yov!ty7t)EqBmP)QSPq+3dYAqd(^i1#&y6V~nGf;}+%vzb{K49$EMTt5i(@s7<L-3v<vgC91Y|K^g(KL')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_mul_even_odd(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
