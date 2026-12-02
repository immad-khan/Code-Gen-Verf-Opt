
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_position as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RYjWB^3^tE6n1`LxhEAtL7)sL68{`C>fPcM(ubUJ26fH8fgk(v(YbP@iV6WcVPuhL2vMl>Oc^_Rq{!A{UZpau2JUg9kUsh8f&9`y)C9bG}obly?y{zurpY<nXnBlWIK3g&k#C6{asdM<&5LjEy8N*D`nzzfYFBUB;aiK}%<yF^R%P&l#wL*g;oERFpYaj)X5;Ooqy<!YxD)}%*HEYyWpu#d3d7u9g$c7m)YWYu!T+8ViMAi>LKu!G>2$x$Jfgl^|CN7_Wd;tP4>Tf{41Ni}D8<!F*-)4l0V3<kBm}#Kr%arg_{FEF}ArvU7iPaN|!!1zZW+eVQRQ<@+aD$7m!DY~DA#-M><k`#1vVYVBG!YII+zAmiMSpU@E5s&I9Mf)Gv{L1JNC4U*>pGHL2szi<;CzOX);!Fdb%k6@*NAPLB{N)WLTK5|3mK7&Xje8KQ!4m$pNN+`7J)$=K15FD9+xPtQM=-tvWLSF5}j_IbzR!=Tv63-yZmL?rbt}T42y8q!d21kDe6j^KBiWRZvMEM1)5ZFyHW!FfI@~A0Yyhd&FUrs<^*cR0x1uZ*+Y2y5K~G|tgtpg`Y?rU=FGbRCRT)$oOAth$H=P>Z<zxyZVT3QY29;&{we_NPIc8D$WI^#G~xxwFCfQY&?me$X*Wy_CkTFqqP(cfT(ORPcW1^a>LPcPJuIv~_Op7^HNC)qe_ZFIocINxm_w0p>+JfIYh5a=14fbvn2DV7%_9U=EU$?Oz@j!8p1idJ8c_BkW7ImWWNXFFNm3FwaY-CJ|0tvPDr}uwVkX#Az=(@aC}vIWxxqa3cw6B|eaJ{d&OK#%ciN*Q_go|Pk6G{}$tw7q+m+Jia&$9%8WHxJ-Bm#iVX!#XHxBPmSB`GZ4b{zaYNB*y^@f(XN4m@Z&1|A|GwsF<3r6Hn)KI@3l8&ZFmLYRYdO-%>jePj^XALTeX;*)Vs?#T-CTvZ2er;V$ng8m)mp|=DK@3()z7c0l)0F1{Cm*qEaulavg@1=p1o?+l*8)q7XIBjDr0~!ZkuW+h9g!h?Xc}`f$<6SD8H=k5r1}%iAsjVpPx_rtxr*0%7y^^%cNY9=_Za=IQPb~1tozmUe(T!gPtLC>DRO+CC^m(o!w)hdLo~<aSU%yC>kQYrJLi9x{{f0f_tF')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_position(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
