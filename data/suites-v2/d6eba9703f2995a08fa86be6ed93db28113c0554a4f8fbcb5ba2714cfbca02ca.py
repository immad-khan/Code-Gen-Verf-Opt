
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_parenthesis as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02y{cBBO93OkpFl({qZ8q<_u?a22EZb~YBZ-B?v3uINai4R2&mA^Nk|asqk|ggWNs=TXNs{FE?LYC8b6@v)&V8P9&U1Hm`RU&KJm2^4=lgQb9f=eb6@`jNCfFZCm9fFNVY2#$K7-7t9vYgIKIqI)Ots<^Vf_tF+Tp&?P+96%_I9#%G-hZGY#<sMDouXRTn!gdsr`}p`DYq4>th<}EN<wQZqX#XoXAWn$Ac2aOp~VI(G=vaz?*pq(Y$z#n3*N6MB=(MF_TeOiKvlSN9yTFJyR;Q8p(>8eNuxbD@1%UVF`J&kb8U9NL4XnpXP8rNnNkyd@}76*5OH`k})(Nd3T9jvA?spW!S#jUlo0|Xd!B-PsGb|!@*)C@A9ur7OzyqmwKTq!(k+-LrA^He^AWi51(;ahDw$@P2$aS#HbNjH@bS`QFgYl6)0>;E+J$rgItSNB2$elm#dMgw6mk#2vakj&9O^Tii9;t*$Y`PgG|FZ)Ur}$k31Lak^i_qtaufHvJ)+6M3cB^n5+e~B6C;?P5#i5i@8mxa)w9>waem~XZAg6UL4oW(%NvDdtHtW7R+?mic-y>Mvn&&SzJ$P??&xYV>;{vJ$O|GlG67(@P1ZKo3=7?c5*7XZnI0)30$C{-U)W2miF9vqSB&MF7=|sRepMl14?^QK((Mw>_XX(G`dIm#)7He1E|x;)j76ug{1Iv`5>z8kY&hHNs-2FQ#LpC;mPdLj+YHb#u^<7BjXYTLllL6)Y~T9d(?Ko2nsAq(phu_593N&)PXLxD~cv;5Fpzfq!=?3MRf*}D~pbC8=Oka$wJmeLNbSQG=MC%t|d$-kk-m+m|pE(>bw7DI*1l%<KG%ip}w_A0hGn7dk?@NbQ;A_Ap@6=+Zi;Vl?N&ZZg-#3Q8|m!7Q{Rr25jJ*LxvU^$h_8u6bR3YUnAHz7dW$^#mdU%A~HO7ON;UXKVAiJ2~D1B%JXH?WhCt{z%)%_<BGVS2vd2LL**Dp4qZoSPgS!?s_A5b<nyMZrTPtlDjwxy`W9Mn13}^53kvwWbQ?|F=C)n>8F}yoaEE{6fqki7xiQ`49w+$r6VT(DeSQzMd{TOeRH%j8Kl&eVE8@V(&Xcjt^hoq{qVb!^6Qt?mJ<{`ZiCi~<XQ=W1m@qg#Z~k~>KSy)dB-y;S48eeWfl?0T04HGF&`W+x8Dl-ZLTQx%{G@BI@pemKugu<{*b2^OdW&~GoS6I`KOj@@K=$wiM(<JAv)o|_%j<tM4L_jO*O-Qu{hN27j)M4z29_rN)-vfco<-$8`+LvlJQ1!0R%S|kLER;`29v(xQMuK&uX`{Y32&oscs@Bidhs1Enq6v2JhT&Yg?^xnhmf=XWz;yLM?bken(vKBXy^AA7oYqp^>;$XUy_|Neg')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_parenthesis(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
