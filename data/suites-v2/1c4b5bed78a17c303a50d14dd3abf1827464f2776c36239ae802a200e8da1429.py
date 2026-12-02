
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import left_insertion as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02xPfrt35Z`vUvJ|99ZTS<U3F*a);X*u^5F>OEuvKKms7Dh@Es5|@#P#e&&qj}4QIDQXOz`Fh@C2V=zd|p#Gp}#AuW#OVO%3!i?fXCTo8Qcvx5o{`Fs_=%>EP#y6$n2C0-8QHGa$|df<e=1pUU7LGsPIgsix@bK6OCZ)euvCqrH0+x`*W*KqcP>kp%&x{s;(|?2m!C2%-pL0>l)EOCT<T$iXfn?Z>2qW?T#_n$g{SU6EcgMt58EP6j<&v-dc?Nj6-9hlAPmFDEA_{v<T>(EJrNxl1xJ+TeuA7zHNjb>J1pab4GO9eEg$x)2I=DX8OR*v4M@o;T1~TU)+Wed?v>8=h6!a@IYoI={{2Wjb!4YZ*FuG(2!jAi#hdtPt9UP)<lT5%w0yZUmRGWe8^58fUOla%W&Pxh_}ICf(G+XK?A&<30DjxBY<7XSfG_R2rvcSDLgx%@ER(o<~TF+K-(Ze@fq%4|{a4-{IauV)y!2Xs>Hb(}fxD``0il>fvFtH26`b$_X{)b?4~w&L^Y*A}4Fl=jHWww0Jnmc_;#yqN8q?jL^LP8_voJ6$z(B+(;+mMv~B<5*x^Bp+?^VjoviFbktPL^fC)utWs|B40e>NG|l~IkJ`ernO$7pxU;t6vFd_~Qj?=+Kdf!8Jil9=KQh=#aPAD+Qk$8szMXqFbBKC+>HU{#mS_t|6m~b}be&KnsfBRFd+8LiG)~Scx<xss82(e~SEA|1@2=qXQtmDshSS{E)#kXd$jvIqMYmtFY^hOETnBN77ihN)ge+zYhKN>HhQFM-%z=fAAZ|l%+l8_OZ8fl$p*v(O@->#UDsdxN(u%>+SW!&)Z=CYS2~MSzV-UC@#9ZU}et}j)_4-%3KC$~nV@(-p$<Z(#6B2_4uQ-XY&GpEVgr%X{4I+rrk~q5m=#nE%=?7kD)RU8(KS)AbKTzmyqARooG;DT;ZlEiv+O^j&KEMCDdQ(#vM<ove(onF7Ub6_Kl+&Oal9}rdiCJ<TVM|C8WdiD%MaVYGl^x~H#@nH_wNKLrA9g>k9tPRdiM_dYX+s*cAqK5o$Kyn!e)wSm>s^1&AaiAhetD8~XB{-Su_kH&zg8YnFE&fyny9?Y$RbC_lXW`rlqi%^p`OxM7yvx^s{znq=?HBpZj4t&&+jSq?H2`bUh!QA!PT!R9TU{2XH;2Tr<u{ZzobP`zM=536a_GtqxxNaqV9H6T>a!0!h+$($NmBv=AKX')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_left_insertion(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
