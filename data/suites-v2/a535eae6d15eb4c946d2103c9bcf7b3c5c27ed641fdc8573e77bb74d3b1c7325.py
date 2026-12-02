
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import lps as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E7IdjuM6plFqBtSS5AVeW#fFa!HWH?4zJ2(lk6DJHf1vAia&M>F|COr)$HGhGMk_LVN9Tk)m%>Dp+Y)e{w&-<P%$ASQZ3R}{?eeZks?&|BKuCA^ltH0)Ie@nd!h0?q;QLZ@k8@;ynZXz1ns@zI`vfLQ0-_GmxIJ|e(tt>d@31^{LaHh&PDy2fznVfg(uk{9`>@VdPZ+gYT)bzsa+%>m6f4!<IGu6T^e-)CgcZ17cgKsx@(dDnh_dN<O-Gf8h!?z*7fTE9JClp3PK)D?$H=03DZ^VIvAqz>jfY%nB;uxujT>;3wNIuqJ-D*xT5T^%m>X5Q8VvT;JKHy18#JX?733&lj8k58rj&Qb-ArBz=EKA)9nls3L8U%O9*wtgmxtFlgy*Rc<wt?P(gin^Iy~sTvPB6|imtGi!K1rIhoFcI}LB+$!qAv_Q*QBUFN@AAy$Ijw<9T~z2gMys`HhMP+Mjj_%bx5?xtbt9+I6R4*4<~3yE~@Km9#9~q8a*WfVpXS)?derTfScl~>iMMT-Hz4GLaZB`FMx41gFFhwv6Ev_3>u%5ynW#$V+ow?lg`oOp}|Nk9!`J|_R~X2g%;>Taw2&!3bqs|BPgz75+R`9iS*l=SXxPb5o|BG$FMG9@cN`19*A*?z)1dIkH<M%wHf)Rk+nxyajD#t?e?%fPOv5=OWVEb7#mu$*@!>iOJ-wrOpBA9oS0_I^3wBG%L`y_y$%1_90?l6d8@w=j?Jx$bb&ceR%g}t9P%HqCgr&W`kjH=Z;YB1Pi>VJAv-y97bhi3XI-UX(syJ5j$`QJ@R`=+5raa^G^K}<vmPh5sf|A(Mq3P|19SPq$p4{jnrxh6TUjd<e4``1*vWMnmr%yIVdM&&@^qC2we%J;n#sVyO7QSFOy=z%HdcKU8T~*+Z7Uo;QL(I<S(24&6>qqxio#C<K@o*_@_K$83-9Ml3U9{@R?Oo6YR`CZG>0c$!C1Yfbd#+xQLnKBz!S1Bxfz`!rK2S%738bfYY?|SfxNq4EY6jm+$-JpALHw%ygSmG3o!ABm?SKr{6}uqjf7XIQSc`*HLJB>ApTd&V7m~wB<AH3fKAI_{Ry4C!^ja=s7rshHxkHP=Ao6$-|nt&=&lcKS?xC_aO#!aOH%owG5<ckE=90ZHr4hN*%#EUE5>ek8bnTByCXXilwWdlv|jHvV(FP8J<l=UQ9NipMElX`q$JTX6yj-EcP1V#DYNz@#|(Gg)P5UQ`Jd@4mFdafioT<}cZMJm%Jx!!Aj-4jk!+I(VzNZKkE|mk3;ltW$Mu&`pUW`<0i+RYHfyolG}(Rcmqdn}P;&6}iUpX~KD>5BDD@(nDG{&>2<(bdHzl!^8L<YKf<($(h0`a6nh77w{7S166`8+EbD~1{PXac9y%iwV$$P-}u8?okQA+P3J<v)ZlrBYx5)Uhi^do_#1MMfT+tIs}Ulvvgst{*-3IV=V_LU}!%$R&A_zMzEKSS(e>;Z+{p@PD{AEz$X2BY1grD&Gv)d#Dja7{!$DVndLY<s7AwM4c29V?FNhX`<MGXlN2KKv82AR-z')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_lps(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
