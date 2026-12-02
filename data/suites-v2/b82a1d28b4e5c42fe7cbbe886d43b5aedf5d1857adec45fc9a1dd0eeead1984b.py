
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FaOK%i03?6oeea!5#ZMR!Wix3C|swy}k@dJ=R;=m7pU$95!%7Gu+Bc}+7$BByf#G`S>aUM>#^x)1+V#ogM*iQE1T~QQg<BMzUzqhlNDE*{Hnv7f0jC!I<O|EM)(PYz-7d_`3XH}ZOtDf3`jH)N<aX+A5+U#n9Q)^8YoV~#*>h+Kv^#0rasXv<hZb@^Xr)r{p>2E(<vi+gSr<PF8LQg%G5#+289MG{ui#0gSRLcc2LxVu?XG}&Op~xSl5@bi)sZtYa*oay;?oDh?`fuvC930<(S~0`Gi)&2|@fFAhy`s%=c-E+}rYjv0<+qnQSd4#eMa+Pe!e)RpDg)(9iCPb3EPb<*<j!{UG7Q`s%2*)NsRN2p+}}5ukvmB1o}RcB%#?PY1*9MrFEQ1890p{K%hkR$4cMnNYWU`|CWOhk2K!-QWz23&koQQw@jBgLdMx)))uYydD9m2l??YhcK^e#Nb;H=}6cr|1ngf}XjMGhqSK^_S59g!+Hs1*BwU5)18{HE#v_P;Y)DZTh<PnXd8po2-84Qq|w&znT9dW~vuWE_<a#d>#9AOF=6plNEo!F!a1q3}UA{oH~z;u$boSkP?N1n6z^fnRLI>77p%P>Ay!qAik0#AD`#MeF}A%#D%Wpv7?^jNexF`l>9bUA=~-kV0k)eHtmNi%LL9d5$B+*Q@DLpLpV2$v~7y(*lINM;@fUXsig$evzfc%i9#j56Fm4G1c;1qqshgtpDQX=%Uj*tGK?C?+$RZ>NcFG6PXJrMKAdN^-nqP))6J7^L<^ehFu?kYBP+nN>=ld16ce=Sd9C1&$>py$abDHXah^fNpP?Emu+gElf?}N!YwQ=R253^4&beKKM3c?9$T-KcWcwnREKY`x$8`<QgCy$PI_IO^RHsQtB>qe|pDTvN&2g;z+PJ$M}?ASFD2~7c>icGUP;4h^5C1Ptp@yLjlC5KlwJSNYf&kBRuKBrMFSJ;sYvrITP;6jWan4-pd(jf%lw);%Ud3ahf8s!=(GwVk0|uPZ&MY697L3)O`qLG;$LLf$!KLz90m`ZwakZ89buEs3J|3AW@y*w@~rkcf{a-IG>w~mn#8Okw!?ck6gEB2h@fSF<5p+gu`;+Sizf5lD0(X-d2iI2%w6q6}iO+QYUJZ;4&jE{VEtHlf$zsrd*!!>c$oHp2uPHTj%l5>}MC(n&CUR_ilrdkSTGrW*CJpI;<+7Gk|);*psXx26>y2)a!EL6|;>D7EX1>)Ur;--WKu*g+s4#$l#gMND2Qk@`>HyWVW)V3XobMJ#bpsM=v$<`^c3e(83Lhx75G@X;qfEdS=&ctp5jnb}Q8')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
