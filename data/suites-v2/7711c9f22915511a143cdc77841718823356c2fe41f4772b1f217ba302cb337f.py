
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_nonagonal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${6;OHWfl6bJCz7gAb5QG6>lSf5oWQ2L-iTl#*#=tDG6D4M1=>RqsLVPaxTK=C^e!`_6L8WZDZz{G_FW5mtfxM6K#&q=2I>w=;A%{gc0&YiilTazT|hGtjQ`ls}?np&XsGbp5w<c}JppTw&@l$yuaCq2@%el7Of)1Qp($kv}E>m`Vs5s_QIO6oAO<`r&QGG?FxHS$rcFfAev<n<&}m=Ycu`jCJMYHB*>;1iLG^%sm4?3ii3V^k$giOm8C7dV448H!O#Fp^u0w3+)Ehq=xQZ>pMEaKG@4%$poMLy9^#@-SAG#550M1w?M$w48_BBz4xa5IHF#wORwrO7Zh3(-0XHk*TMSIf%?r=i+^sPo89J0c4g}%ngztNu{B_OVn?S+hR~(OU)g8XHF5hS6zt0iiL!`yuAf*hw%KsS_CRjandMM4vR?3@!wEES*FhJmoWbTucQZLiKP4j#7(j}0`={p{!U;!4E5)z^PmE`KHfhrkSfXNS5Pe?s+lVvi%_k=&sBw78_B*Iq{wr708%2+)<7yG@1KKAkQA?hlt~(OkkcgUBOq~py-AR}Bzp}I5APy7h>n^Vo~dbGr7>8639$mj)gK{Pfm77^unTg>NRACbu1)0bU)5u-mrs)ua*ZV4@jDpg-RlDh@iY2C#z|JMfXwi@uz}2z<ez|y@|v4K3?#2{bUVq;b&x2DISS(7$~Qq)NS>{MIQcEy0y)VCT?cZWWLpms;jzLX=Sco`gIpkydqB>TBrs-x<SULvAKBV4+%7VGuRCv`i+qd>ATHj4w?QtEXpHc#qwSMoeOrQe-AkS8c%Pjh`2zQu%r~44=V0ZNei>wt<Qt5rjPMs@5bAVE|KF6c_SZ(WQifSkr1BVczRWB94$ss*-UBkoB%j}5$l^C{i9<}78cS>U2LAy<U5pn')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_nonagonal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
