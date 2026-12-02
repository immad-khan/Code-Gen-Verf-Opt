
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import next_Perfect_Square as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Xkz`($u$$Xm;NWD}B5h_5!4JN_{A~=ymiohZQ$ZCH7|Ns9b1CmI(eCzAL9deuwFIkXva)T5zB8%{Y2wo(S%x^%mzzX4JF+hL=syYWJeuhjzFMfo`{|8@LGZ`L!Wrd04FoX07cxf(X1~VH)+JQ{Cxf522oO<ERhiY!R?xa^I70g5(z}|$3hM=nXwo&)&|9#A8F8YUVe>%gJ$nAUEzS^Veb~>#%F@Ny~RME`87`hj|$oO@Aj~J>;GXG$xWBcvzHjhgPRb6^m;k}^$-n?kO`+eGTU;kt-R8er?FyacQ%&!<R(yGBPRQrz!&Foh;mL&pdtZ1TAEa%w7r*NZ*zNl4s^WPucZ@)48c7f^U_S4hQ{pMkFtoml#543PSuxHDw<wa=rzx<ExdN**QgX_9`*2L6I2i>e7)>5(AjBo5w)oz}9Q*V+Sx@&Iy>bh3v@Egs9$FDwI3ZDHJO|&?pD<G<o5iK+l-(R>|AMy`Pts39uUn`5zQd#;{<1VonM{zValzRtEv*bZnyJ@?(QS>Bq(FZIJHOGYiquF-QHKJ{EAG*u#$gBG|Mxw{*<aKWGubj|xBq-uC74^R%V((CB)|6ZO(esHTdd^KheYqmxoB<1(E%SDF_IS7aL33wT=$1^iW$0<|PW+^5^BZOdP}AxE4G(twtVTC?qtw}}LZK39X^#=Z^-`zH&h9t-iDrN7-v!UrqNLEm-$cS;^)-D?EcuEFXZf?tx6t9;QuLg0C2_|e3kyewB4%XKRK1Y1Jt}BrM!Jg6^`p$M1<>45xv8EpaB(nNSVS#4{>RkwBbo`3KFVqxH_$^UCo}KC{5ofcmxjoq$@Vp`%2o@a*=7_Yu3+r{3(eePEC-gTtD&cUpA%PRboy|hmk^8QRn1(3p2qqXUAw{8f^J*0f2)*nCVJ>_T-ctnHwoRx3rlZV%$$wpx6CgXrP;w%-uJX@(BdwA_uVTm*tB1wl>i?&4F1hJgRb_Hv%z+^ZST?4imWRUzBK_|t+^TJk?yPLsjB6P$<*3TwA`2Z9mB0w`)rr3zKWh^G<G@c6f8!s$yT#|_~}~q9nB^!1@SF9j_=Uidj9Vho5UhEH2Z&H*kAW2;H67HdPx=0eBd~r26{R3{Fj@$UoShFXvg&Pm$*&{qvgI07&du@sQuh>9L+`P_KXirb%N1Kp7hhkvK{qi=qYGNGuzI>1RgAT@;^U3PePgpa6NIBPKGmYnxdtoV}TLJE6$+XD!yXw-*@lOZJic##ie%v%+~<I$8nn')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_next_Perfect_Square(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
