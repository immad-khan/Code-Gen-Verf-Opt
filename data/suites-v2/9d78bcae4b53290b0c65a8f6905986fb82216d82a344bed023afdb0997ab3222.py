
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import parse_nested_parens as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E4y>in)5LO&xf-u1W6Fg4F<4M8nWvEloKmnN)P|@LvSMX5r1k?-<lII~$ptnG$yWRWlZci40RG>ogSo`gM`|Z!^=3P})X8&fdeSAG3GGxq}+NXW^U)`UZacj|x>}}uPEMRMYT{8N4XAf}qbjWRY8!@OEBl6J3wShdK^F0BJpVg*9z{FW@auT)k(=p!Tkn(oUZ!MafndW8Dz2XEI(EiogHuuo>fJ~9im~<YK&b@y#PT%Mla&%JmrF;$%`^x7dDyzxKe|g3S=xs^jDdnQXexrpOnoD4CAAO$n<`7h9CYlPrD}r!%fZnd0pnsAX_RRu)p9Y09n73bo{pUq{CwCbV$9{GtA>)bsTXwE=4^iGvj7{6d&q%1e)G4beIUI-fuY9x`qfNc%(#WrbjWiT@OepuWc;yr~WgE?P3ar3nLH2PuW?djBQpbAf?I=jjn&k~@N3UG2(B47yG>5ZfjSEX&L>k9BOsAsMjDqkbrC&1Zs3^Yv+&nRZ)2tetihj_riaRx&@=hpJc9rxrabFkpnG&R<c$}p=D?ZkgTqe2PM9dI#o&a#3Oz66Rev~eMNi`CUnR=dUwX?Bms?Mv38}AySr}(a=GMb7bb<(~olF2Nn`SJJ=mQ^+fpAG@Vr$<s1vCFFEv_96WYfy|-jc7Vw=na9W5bZG{FLxk!k%>GXq33VXX(l+2yXS7@jdn!ywA`6ONa@U)`sV)}&Y52I)%jRw7!qNi(h=rI9_O$3FseMfi?^@w^Jw}1^C-4c#$}3yeOm^D_T@f<LVQR+8b};cZXF%I^T>D9hRNqp`Ge+te<s9-q{b?Kh*Ht<cco#6#Wd07xPQ#JLnU$Nsk(>i<OOm5FVusSee>k<Z*{$wf<s_8$jZX_5`gmHjP$h-?S;X+H<|`lwI|5q8dDg^1c}`46yQMIR8ZWsT&b2F?PhLs_yzuLyRQ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_parse_nested_parens(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
