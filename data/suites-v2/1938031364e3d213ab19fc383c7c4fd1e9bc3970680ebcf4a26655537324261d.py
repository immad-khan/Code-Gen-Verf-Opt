
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import multiply_int as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$`O-NKx6uxg}6s?7tg;5zM(d0j4=07P?17!_Ln)#Eai;6TxCz2BLq0!1kLP4tvBEn^>s7;$7ji^<tBxpO(Dng~^y=mTiy?OWCd(NG4ah?0-p8L-E&iTH3?rcml#wz?9zSO_?4r|zL4eO~P>^{y(4Ke#uJ^wgh4SCj3#yy_09y7Ky_Hq9K&7LInMQ4&{f3r~5THam#X3uKPa+?pDCH1w)m!X^}oLFWWo1S<c?rk5ODZBIZX7}Z^6HK&?74Xg^lBqv**X`67)UMENu!m#zx_7JV%vs<3tNv)$rWnH_5xT|_ozuB>RbuG2$KF5#X+j|J-TtrSLN<9I1MJ7ioTBjP03I@B=3}eHUnjfIT@=j#IAEemn{39|x@X2%b7<z!K-G|7X5#~ZRb<<mWETTcv1`0D3uPZld)oY1wt-oC;+UntK5?}M%}+X7<ZXE9_DaotfmD)7{Z#bP?f%LD?&P{h4MmLs#J26EBsvpXLn|6OC>D(mUFnR*BL>Vg7U+0<>scKk4U0s6lx$=qV#>6Fw*lJu*xdNb>$@sNC*vATVz8S~BnmY&c}1glmA{UgsrV2p3j>3sM=skt+t}C{y^xU}CM;OIMm(;X7+2#~K4KwjVUWa2Do7t|h}8sZyQN(7>9uzSb%HO$0aB1fI!w~2WGpCCQ38aH162f~;k=Ep&iRpj!=gk6l|)M~tCnc|*9QAR>67C-M>U1_$!zE#dmse8H1>J$UM(6lehNA1S17na9$wj3wgD@9ZoK|VNeh}#gNMZ6A<1XIyH1z9J3??8)B!m2rYC;+$451cM-EXW32*_<q!86Ew5IOwc-YkJ!<PlcCp1u6R@nqThFmAaT9j)AD6XmBRcRz8)B(1weUEG&mAb7olo`Yk)IvV%30@m+Wkd<BBbw^4lxSNGSN-CCF>3~@Fc}LHmkPHN!K4Dbz)KIq(?f-5>P>XRVxpa)ipsHw#4yWtOTT~c()m6=kU4LlkuYG-yjpy?VmQhK0K;LrE0Rlv=LvGNpta240r0CDaZphPtSACEPWQR+-3eR<lE_c!ON4Z0sn2|%OyK2l`_qI7cY;*!Jc@d}<4)OF7u7%dz|>@6(K%KBD0Hhy-A^^@00UrV>hB9ajkHuqO|Aqk=vK48gh(7-X_;!55Ks3yfT3dA>5MBcg$}_&?f`uCxfxC$E`e14P984MM+f(}h0AkG5ww@X4|9tE<Y5lVL4DKld}e~ro(!T_XtV|JYz*w&G{|l?m%Zp)nJK>^%8|_u2Ya3;Ubie~!+>?l!EESJ`Zo@f>|%1+Y<cmqZ$Y#}!<8ZX8za)!t4;%c`A>o4{{Zf}u^|')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_multiply_int(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
