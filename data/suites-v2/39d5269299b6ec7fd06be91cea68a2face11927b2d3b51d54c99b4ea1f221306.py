
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Max_Num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RPe>F|7@u{V{i8T5B!&c`lA4#mGQvc~OLfazi3&j)PA;XZ5ryKRghbTJgHd#fZXL3`RggkKLUf2g5E9c4O9_RASV--Ai}T+5_WNevsF$}h%lH5LeSh98IEG<VnhSyCPm7s666`6F#SZrBG$!9qY!PI$zxiRYBbYqmjMNz|0#y9(IFk_P^btno9Dr0gTLdZ6tTd{~7F8n5ju3lgPjUVfMA)Y~KOcA5gRT;wNzlKkhzfO~jPxm{=cAK?Nzmu9!=`Lh4UMs<=Dp{NB0^HGDoKbFGKFAOCKp%TU7Fh}#968%AW*}xfPn-mo1%YLXJdiF=mpbPXUu<~R2kf}--Sw`fM-Bynd})zDamB@-^1i%5bNm<V5A|0w7HKCvWZwRP$LC7tY><P^T_-!3n{LUD!;1CAd_fPMy=M5kw$r^zhnBF<tP0}w0Zg)_bKTYhGU=+>K}d|$IzEKn&RN<*LzP@&}B+GLV2@PFgwtKAqZ=S8#hn{QE7ADdh|1rDJX;A?YXFX!bf4_W=!h2pdbJMORfYkO&FHYeiA)es|f>98WS=Mu+nxpoqoBrF{o2uasJ(spiZWgEBPa*boZK~ciw=v+~yY^vl27>enXUmt*s_%cnF0pRTs`or%l4#MogJI7RBhp>7rBeN1ka<FTu1RPcPsEM&H$rDha3CFEM@GxC_vL&3z3tbk!Gzfw^E?0Gc1HM=-Es<^s+~v#+qeu35#x=C%E0#oItIvF&NhO97yId0t}mDw;y}O%%%^L_RlaXv8MV1hm5$Tr|0~RUVXJk4<@Q@L_z)g9?Ph@};!Xnko|~STyO~fgHh`9T`f<<xCiieqJsi5)afC>`YIfct9o*?B8dGr?CAg$7MRns9u*FSjpsNMrzO5B}<JSR-B;DdY_!%;kxGc286X<(At}8q96uTI?}+fykdG@IpF$Ohi=295-A3M$1P1w95)y0P}pe?|DM~}TH=j}s-_8zX(2Rm0A7-(h3+CsT|YPSl||HVM#%MzjMLysb*<*a0h|r;#PQ`fGImBNzmX*=rT#-ZL}D1xf*OAPlSy?X@3nQ$p{EwrYiw5rwvV?hf3egod9M^8$?t!huJ-&Sf+6Gaok^@#sRd5*b8YS?R;zmbDwi@(cLQndYi#x2BtZq1%bO&IL|;qW<$}Q$a#m9jcP`5JwOtMY*ecwq=`_h(g^ybvu+LA!;Pwq>mFBnYaP!c({8Q=|uPT@S?E_TfR)+NGgfk=eD%~rybcvC#%-&F?Is!LjwXi|HU--_Y^f@I~QjC7g6PCFAiO97il>P$|9^T*')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Max_Num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
