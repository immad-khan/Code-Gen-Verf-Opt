
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import long_words as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dh%}>-&5bu7l%g0KVu$UldUNnLjqZm(uAtpu-CLFwI%pOdE((P{9UE76~XTrgoH~&8P3-}i}**CB4ww-zX0OhiTc4ppu{N^|FdePG~ZKHBg_WoQ}ydTbnr=!lG&n%beZ0HP3M?X5U`X;mWzIm*hMjOOxQjE_<MEG<d^C2)Pe)z)Ju|~o~Xs`{>>;7|I_aBF9Q{r{Q9XOz7Tkfb`0uBFBD5#02kM+HM#tw`_#>|ezShr^%G1eapzdJ5tY;=4w{&C9NH6dH^WO>Dt<rPnsSA{IENm*X^MFaEBwD)tawZ$pnk+Z_g`lw^MmaCr_&Z#}<o8y6Vz($4({)&HWqi>Ent_*aMkmhp{vC#N|5MS#Uwmrx$MAR*C^{Q;SkSM1aeKjwPJ|TP<lP+VkkR@q&5gFc488)&l=g(tBna8>>PA1f82tARO*x8LDX$Is)aUNEybSoi138uUf=za}WPz?g$61AIxD5c^9^tRURbwj%>Y1a{0kK0^MI`arQ^MVLbHdr25KxtYXLs^K(tC$kutZ?VNWX1b;u29iRs-neXrX=FNRB0Eh>Tt`+a52A1^}Ij^VTp&F{4IkkTNVaEk-i7yw<vi&9VpP)Pcn>EfV(bdgtFu=1PcWxtV4D>Hy{ORJ?BWmP*_Sp!BAmgCVUz1=y@HQGf1m!($^^bB{HW(p57?u1_jz|#xKkc0G@kltqcfV?&l2`hJ8tw8GDNy&)a1+qRTw6fyJzLlS5qheRzlHS`h|Fzeiy9PbXkr@i0QPblwoB=n%7_3ui~LOngLW+boEV1h*U7^*5cJf~1C(@8gaLn^du`SuzoyqOW%UaoasrSDY9~aQa#f`eNj|aTg<W0?{u>yw<TN>&aKtbJrh?%QsWsB}c@oYY|vEi@?aqw^O7caVrO21|q3|4rz8ZO)EmQGofCBar|`><Dw3Q4l2Ee8ox}Ti9gi4R0(4P4$^xkCdgZqWW0=<sgr)vw~3M8qGV#NmP*p5mK^xEvPM;L3AzX}pDC~v<zoVzb;Yz;O|u?}Xo<A1n4Wx#q%N`~1-=lhq!_@T4R)m+Z;oRkra4JV;^K;qTGnoeYWIz5+`_d>p$8cG&x@TBsbPycC!J8Bmq<OC1Q#V?E0WrrdwhJQSwIHV>rFFhBJMbOAq2lq5G1NL8qPbJY)o+e|6xm@??!Crf;fI64o_>6_?~u1H^>=eLr2dW38Kup1wxQC4X1o!ffWft`-Kj_rJ*msR&{&CJ?v$w2WHl4EIH|!Z$xlf!Sxsrc9YvFZ2#o#^fwB2yWsY#cKfU#ba3LEfpW?vIap)y2D6<Us$>QgYn^Ix#!@{yv66KG6Y#oP7}I?E2k}oc@I5ee0rC9>+TwO2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_long_words(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
