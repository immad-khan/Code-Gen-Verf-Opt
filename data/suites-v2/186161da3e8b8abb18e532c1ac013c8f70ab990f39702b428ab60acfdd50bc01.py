
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import median_numbers as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G!O>2`u5DrvBh!9JZVv%SOL`tI|f>Jz4kSZu11j#`>Nd15p>}4+=M2aAIDFyK&9z=xV&7aVp&_B>q&1w3P`avq_A!cTnd1rPvUM69m-PxJvnVEezmnxOY?8N58=m)0JTtU+rnSg6I1UrtVj^-3%Rf`=(a~{oY#Ew|(Fs?M55v({E4u`NiGR3!%36u8RU&L@j@dL4A@i~eh)Z$oZH&k#LgAG#_+mQR<F=8hyM$3EX7+DA>4Msu3A^g`8<1o4<lV2ZwKEh@4Ig`XmsZpF~tk0(G9(V4io;zzf`;K(=HHULCXGAj)*R%FqQ^lCab8|KpWSGzO@Z1H9wf+<50C%G&5;0tixejfKI9!VPEPl%d&*z4uMk0pGaV!PtmuSSil-kZ)pIaIW`Mhd<wnapar5$U_xvTMU*45{=I8Inpm2I3{gFD&}*JB;vw6a&T`Jpl;IpL=D=_&E|^`sp5@GW~^RqMJg#`!dH-bwVMy3Y3l(^VCt*uK;*(5|~lk1c2p)+a4<B2=IEEH7n|cE$MGCAvCdJl4%}MnrHwkPi3b9^;usHUA*trJt=&W^v4n)Vah;KD7BAsC1;!Vp7*LT4zlg%alrxpP$4A51FTl4h?AquR}{4W>=C_%v0$xog5sC?W1y@!4t%uC43IDbHc=#)=M`vdLQP_#1Wstp3@o0jvb$6_zPnE49U+W)9-ZY^L(7GI8Gy-8t0ST0r`B9+_$awy|h@*zYojyzK+x`{6g$itY29)u8)d!Tqb7m((pR3`?MIv@SB9c3#ho?B)lwT_2Wv&&#b5%e2=YbJJZ$`i($qvP;52Hp_9#_*ztV6wRJ{Zt5D&cJ-08@J=M0%oubOjvoSq}G}D_3fAHLUdtdohVZ`A>qV1NxD^4RF1KjV9&utmwJn%kROj`)(k^f|Q*%Mxv>(5Dkjck5^{a|LnTDB&D4u7#&O;$?dXJlQw&D9c>-<*)@zL#Lqk?P;gzPu02=hx)Eu4-$)Tcan;>#k#mo6yzEn&!~fSpESD6|t@')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_median_numbers(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
