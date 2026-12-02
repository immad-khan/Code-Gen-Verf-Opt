
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_starta_endb as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhTWeE65Ke4JOsrUoAhs5ZEsaWjNCH0SQ&LGqQ$e&MMTObqK~nJfB+vc^e~dpR{WG3Dx1HIYy`1!D9vZTjnQw02%=T(ttJR)vT-D>RWfMTepHJg_;by!rj8~@PVyOeu>1-y%d_FH0S2eZYj26pYf1nm_020`c8r08DB!6ocZsm&uyxN9TFuuNpPJ$qkce5?|1^5V2CGAUW#wL%xoX*ZqF4d`RD0G_`TJd=?J4eUw>Zs7^$NHX2^j>-xdP2WN9kwI4l_z;q3$HHm>XFoMVu=5OU@;vPepL!}50kj<^5FUuU6;Y(2J$GE>UB??bD(Di<1GScRR_BXz&dz?XgTH_>v!*ckRPGP1A%#B3Kkw$<@g8A1i7aK0|-ONNEZ?qF;>@sqYO;d&7{Oog&jsv=6;`nn*IogNL$L+ID)gC3PHuD$$Ma6HvvD)GTXymEqRKt-eF2c&cZ-`yd5bcu$ax{9xOCYJ*IL^;e7qQOh~qL2&l`4n0FlY7(z+UIW#;1Vt)fZPCh6xZ%HJ>M0#`e1obUj2H3e5G)sSmMyvv@B<4TL#k`6PdBaerB`AG+p%SjWlg|Q1p>5$Ey2TJQLySFqWnx|lVK^V}XEfp&f>w2brnl6IO2%1PXo1*TaYbLedp}gFFN*k8lZ<Tl{Eg}$sR}1m{)dv$$J`e#Kp}HpIy8Eto(u&>9|HXWU~kk5Ca9aZpO9H7v?lPi*Xv9i^7J6$4CY2m{k9<Hyjmj`*=t}xnrxr*%E)d`fyY(A1Zrav_a>$DS)j)Wpg)y2iz;a?u<`8KTM03?n<EK+$aFnqVUAIwYvhkHe05@bBE8_wxKLPFsPIR?+|W+FNUYf}9JQ3=PSXEQRRd%ikCqumMegJt$b19b^!P2jOdKywe+3P_GYAwW_(l;l9q5CDNxPXoBH)+3#I6l<jWKfHLY)j}9>B<w*;1wcpOqfR5q$j{kFf9mZeE~s{#WDa;b@)fze+wk>BZjqgR4@uv$F5jT;X{97gt1N%K')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_starta_endb(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert (out if isinstance(out, bool) else out is not None) == expected
