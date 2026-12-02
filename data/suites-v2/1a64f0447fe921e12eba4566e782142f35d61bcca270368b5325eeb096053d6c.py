
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import dog_age as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UFIZRYh7)IZKptwX)5kXN=M;#S++);2DHPOPvecw=@ipnGu6ci*<P*6}%P*6}%P*6}%P*6}%P*6}<7-C^zaSICz3kwtGOc>@QPBLeblkflU|L(hU=iWt8lq#M}WPid+(2zwsZ&rhAHXA{U&8sZpfrL!<8@-7ZK8tn>=(4E+oi;D&)$d--m_eJ(pu<%!$n-h03A8&?4ccUGElikf%$xN8Ge4(uuRB+PR%J5FK$)wyf^M5_pvR^b^x9N{*rtNcyKJ_DKAS{guM1BSc7T58iVC^<LT&>qR64g44A>Nt*<<sJUFq?zJjHa|ETL+xt6q~Ca^@uX<xB}xM{G`jU~?S&v?&EioAuza-x3psL1%V@VViZ}z73lnhHRFClubSOVRH)nw&9F~I?t0kvz^|JePG;GysvoJnYWk`8xCGL>?$@r+_otPH*JoA?>3EeUggefzzt`b$do(t1k+{1K?x(Sx<IDFnMaronapSOsH-lLsdCk6@W+|+WXhbmgsE|7PD?!M%vtcyeJ+!!b><BC>kRi~Jm$<%@XeVtnWQs&!I(4m$h3IET<2C-y~m8(@RtZ*-RBCKlrs-8?KbByC0^?bde(iGqcb*#z>LiY`b@a<elX$l%q<ZooVkmMy*g(#o^<8`rp@LfX3FLhX4-vnw?wH|=c*5ro_Ph@_kB13rfd#^Y4<70Kgwd}Dy!Fd9?oh!V{;wTU~>o4?3uYT;#p@hxp#`02l@zeDF')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_dog_age(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
