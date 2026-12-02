
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import odd_position as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R!Ih&h3}r(ClK>$pV+%+NT=&9lE7&XTP6c$aG4qf|;!Cz*E)GesBuigkl0W|yMe)1*{Pq6$`|)1pQ&_^+`5cxqELB+Q_cDd2>GEF2Vciwpn8Lf$@^sq%Nxv^UhvB=v<@fnQGA^Vg=$jXlu1w?yiCo@o)_12ayc@pG%Tv#GUCD+A?E(s?c9k^ntw`Z>eRt|f@RMn+Nvo+aZn$Y?s<u9utv5|!+}iSmpS1z{pCqZzb66D8nTL2JPvY^qfF*%TdV*WM{F`BV<1oG1WxBAxH6u|c!;ve=6WA*0(;=-jZMvX|?x6i5#I`%!k}d!&DD6zds9>$Q{<^@#)X=+`*>UxvbMz$UV=H9*5wCGzxXurFw&eOfJbCwEvd@DPL4PmKyMy9dOPnAz6#HKB{b<r_%>$5G8SENaTKffT(y>S7!Oh2ZjX`N|I-yM;B0SBv?Qzt=X1JqQgv6xwld9Q)>~nEPXF_02BX)TiwVWP$Zn+UE(Vn?#vKS#AQDzz}kqXqbGhrvpxpQ%%ZdI9rxy*_?iyHbb7XcPg5evZn^>i*U3&iL&K($uE5cx+;Wwti=qd28_s-+E8#hMFgw>BMZw-A7ZO{O`><NG)YHIqMAvlk(+U8fV?IWQ`qp-pg<n0yHB(TJKu5hNfQP$CO>8efr$kwwg*Yi>1hr-SZ%6i&9+T7z7+*N9#)>pr3uGBXT|{rVr~9oG!`;?|{aQ|zXl#N`GS3?1SSBCw`b*F^$ICrWea`sY^lY|cymQDq-6MNVi&fJ?UwiW07`z*gY;j_-;`r_01|?Dhhl09_$!yv5~COoG@v0G{zD>xqlIY-Ni3yAzOP9x<c%n}s%BSR$OiR>5k!o_V>te9gU$FtbBUWT+R+y!9+etH*U2=t_@u6Va<W<qF4YK1KCB?gI0^O3a?4tGC9UnJpsB)k@V{b3|eaU}b~@RMFUh#)f=fim6xhsEr1dC8L1WO#f(ZMZ4%}JV18Hr=Uj0m>!s;>|w6l1}3+&QO5x4<%Z!uAR_NZ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_odd_position(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
