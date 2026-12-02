
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_polite as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${68M^BVt6om(d5j&k>8emz7qV%Fzq9}<au_neC<HCjc+?aeu6DulqS2jfK{u@pF1#EQr{Q#mUmhYLw;la(B<ji~SIrqMI-kCa^NF>^lQ)Tf-R0%AJVdNiE5kpvRW)ZMVOmKaCA`wi)P+}6FCWnIN7)s2ak1<ma6BQxp%Gg9HS8n)xyfWyFVXn@X=~R&YI-M#pWq7sN>jrsVC{MVY$_wmO2Q=BM5w9+LC1RT(XRqJ5XT%&SmY(~bF7wVZN|xuIO*wg6J&AfC<2pA{O<FYu^HNMy3#8psHP9d?O#Od*!7mc#>|O&j`phl7UfI2jN#s3=a+rdcs0Y~SI=89w+I7;*xLY$0+fik$N>aJmURSB}%ynkzBC9UKF6!i5=MJhjo>(ui$@6K0$y-%V!VYi2HR_Dpy@@kDIurE)L-Xd$rZjmz{lI45*A`%>RkNtlR&51#Sye^wRaVuJXM;0eA@fuB&YFhav5=uh1y}9{23`3lc^Z``WLv^YtBR8!uqs2IUgx<>p0}RiWtb;s?!mk>Q^6***nKr#&G!01!Uk_k7WY28*TSs#)*YtKUUxAJ?3vd)JC^Z|9p%hE&u}5I#;W^t@!pf~<jj71?ErRLl_O!lH)=7e6ZYb#9*$X6gR0$q9RSYzOrA3Xo<@qPwtA|x6plLKQkYJ=v!>B@pXq@141;RC);Z5<;E?O^7=?cI!wVEU=sGjpX}#|>$(y;tcR`8pm{kv${0Hw(fjoomy$WWnnM<f1`@XgTBkr_#%MYFT9Q3@t`0+<A&hw2fYTd;Q8<qCI!$sU5IrDc^byii-`%3qI5--01(J9~z%wNV;^P>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_polite(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
