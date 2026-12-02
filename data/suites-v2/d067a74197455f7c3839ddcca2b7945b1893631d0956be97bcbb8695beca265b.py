
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import triangle_area as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${5T3s{U<7@nENWJ}A&JkccG@FZ+It*oN+H(P0~YO*z9kzzXXL~Az5Mk15ia@o{sx=4{~iS9(1VY=5)hNPRe`?N?=YvY;r9}ja*{^yzV&;PyOcfR*K-{rIgP$(30jW#OzQcRMMtJ9}1@<$QS$we)psTN!UDIcCLvFqm&@bOP0P+O}Ofi`CCPpM0?4WNI}t8u-*d0HSstoaq{JwK3`!USe7>}icUQ3s%@L;f#^l$mNTPE+(eruc(in<k`;<COqj%we+SFH_W3a498&Inv(;V3lmKjorHrggoq>OxxMq44|jOT(RGJ2||)GMKjw=9|PDbxt7TdFGtAJ;%?8QoxK1?$G4?z`mRll_)pe;jF=j*WqSh_F{E2^nHvU3Zklv){o41b=-g(j4E?Dn4go{8XyTF0tg8fpySNgRhwb{pzTLadVwrJBx4!nEvjLOb)2p~2ozVzjp>b7B<d69n&lTAD!@oBq*{+Jck6F(5GP}}QPy*l@-f892dEqE_&jb3|Oi>S}yM-I$?9=fUK>PB7{W=>o2sLsy%$9KE;H<ms4M%3MH3%5!p5PLysfTp)%0yXnp4nr%iEkXO1v_s7Xi+Us=|6W2ak!P>9<e6x5gAwTQQfa4w-7RzOKlt~Y5*`<%eO)#$wA2blf@4=>kebQgSchvw$WZpVwvm5hyPs1Brq@Ghh<yG0sM{l$^2)|B-+pLcsqPLQx4#Qn3gY!ic1jU_<KLMI*Y8E(7u{e>)f!qsb%rS-YEc!kv8}EpkHwl@~H4orRNL_>mucpT!lu<*hWJ=0J^^{@!MP5f^tg5drC1~wGem>Sp|)StWPC-pgiM-#cMX!11=U)X27Bm04Ip>QL67KLQLL8ZL>EU1aL+PG>)<EMo7n%S93fZZBQ)!v?>01Dp9Wi=AU?+k+i4U0*n4?`ioN?4Riu7xvQn&uf;;uFnDI^*&^X|0$NyC3d`$EFvQ@<(ct>$0PbGjr9EGvK#Vxgc_P-iAppC-DdY3z_9G-QLMuY=dOLu3hhvv7E~!OGlSb?fL7*JV_(8`-rbBJ70o3>LzNLTpE$UNURYVS0pTc9~#xOjj2|#7)Dt^lBLbR`d)w;isLDs;V`lcRH`fY>+F(P}Ux*Y7>`tYgj-;aMm+j7c-@kG38j|dhQ%#xDb7HuLnv@^%LEqS{E@gm0)JKq6?fv;b|e*o6lC!Wm6pd($lTa-K9nMyzzYnqt%mo7qVqyxROwKM`|MizuOb<aV_nPZ2{tCAT6ycj$y#$|K?LUfYPWtVa80T>b<)MED}9_v(TQSR2QaTx#c9Yq|kH8{&IYHXR+X|np9nXL0}j<1n*`*`WeIBz9@x3>vxxQ}KKSl)yi$Aj^SH3m#VT#U%N@Q@5F%f2~?<=El?a|x#vK+BkXOP$zCgs^iaN^K(>v0Vn^<YjqZ>JsppxN0HG=Ue3QUz4B+Pwi0vo%Botqc*)kyNH%r*6>EHu#9TpodAhFm!5cbL}FfSSaL&=0zZRcSF5r3G<>Rh=ga8#&dV^#uVKsgJ}V*b#KQyGiwKv?h`}oU{9)sWdH^qZg{J#vWucj%{B$4DH;(M9!|$UY%ax`^nibgoR~>SrC;FdYlAVg2ZDE2cOtL!8N0S{Y!6XTCiI$NSIU!DncHE)5U=u<o!Af{|9uJGMBDE@e#f44)g=T)mk!~`iTkw?|?GA&Src2(-3>X)%X<BXeeIftPR{%!!ykNPrM-X!T;2+X`cFh=<!j;V)l%W<(qP>MyQK}pR18M7MV_~b6!0CU?+Zu-')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_triangle_area(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
