
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import largest_divisor as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UHM@&>v6o%jMgb@)7h#fl}?1eIbg+3Hpq6@6pUQAqETVia8h=>6Z7z@Ry3*8Xol7(?&qH&{c+z^ZvxKuk)H_ks9-u(0K=7)Sa=RfD(d+vSH*{*3?oZe}3|B*Tb|K*GlyIX|LWE>=r$v(((Cd-iJ7ZafP%z^|n*{{U(LzWORe!5luWzyr$Fp6wMdUbE0>9YtD#?E=D70F~1$Ygf@VYBwr2RY6p-`ca$t$S0=n1#x2OofCnnWp&QFk~Ia6hNYw3_wmW*$jze;)Kj#QU;mNq!1F#qzL^iW-=Wzp2=*;1ST6Hu}p>_Cz(Vlr#uKLVUmm(CzBLNI1!;tl<`HkI?sVjWHJU>e&hgT1v{@&I+O}IsE}ev43jn1JrrY=tW=P#Od^zN*<#HS8KY+A+WRprX-qz24!_eJdRp<{v0u1N54hF>2;TzP3pvKs@d5~*UgHz0Kj*9-#N=?+I%PMuDgFFLKmV8v=w56(uhy*hbPzEm`~vjp-o=?&Q;=on4!a>one0VOD3f`RNlfM{C#X&fRw~&?oKj9O3sTBiD<LyErc`m>qmZ>A&76f7Nd_^&go|?Cu_5fw2+zh5$bHVjg%piULY2vMfb3?HuB_B<omKHj^Il&w3l?%IlT5_$ODi5)JCuh&{HAwUsh+0n*mg)FlXz<_i3=%S@{Wxt-+~0i*>fw~xH{e+;rHD+r_6j@pp~TEwQENGV<I;bLo}n%73d>XZ^Ja>PZY)6LQHNc)jEq>PubZ4=eF0nkHovH8%+Tea~nQIT<bDwWgQOokyvCka#p(A*?%{7Sts1cK=nIZ{f4`i|JoDa+`)Ib8r3UugM8!?$Oi5w6V4Ge0luBb^W=FZ&6sAatGa`#Ux80H`?wI}q_xZQ@M&kCCd5>+Pa=AD@ouD|pH^C_%vH|41wO@Gt3sKmGs-Gb;2cgXm3U-D0#Dr&NFEdA*M;<a3;4zvAMqx9<2N(g8Y54Gyy2{?*uxy&!zAoRFrQ#DdT!y}xCmL#J~i+e5jG!*vEB>0b95<Y%m?)B<eo1e<{rnqN6c4_!BZ$+aZEINZr~Ga#p%?!h_r!}@V$5k=V5+DUqF)Bxl6a!YJ^V#`&<XfXVL)D<)Ey3kVuE`+>L7>d7M>=JuH7llUawDN}5&a`2|wO{nUEi4W2{KcSqwL+hM+J{{bufQr`')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_largest_divisor(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
