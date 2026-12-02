
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import _sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SBO^?$s5KXtuw&_yRutX3(B!bjRAWn!AKLCjn;>>jq^qSwmzuaFCao_?H-=&@^9zV~Fo8^FMoHzE&n>S-;uRms4_H24RIsErwdKh~5t3PuCJ)R$iHv?eiW=c2Qa>L3EOE<g>QDk@cmvwHL&OLUs5RkhWvir5)@9AAXcf()zScK5?0os+rGTqt@)iCrI3A|#|FH~1zd^PxwOIJyME<^l0h425kQ0Z+QGaTayl?$&eLeT4lUogqy(Wytm(u|je#zW?(+*`wHNGd7n_aKEBpR0HkD*1HAyPvppt-Ipm?e`9^1-<c*BHrYPpDCH!CiFJ*?h$k)^uy4tk~vD+W8ElSG(ghgB>wnFZwp~r`FE|7n9@TwdLknuCT=PMODBFUgqSvJJsZ%SA~r1Ek8SITNG{_e9RTH11<>lQx5*%&*w29Q-H(H?aKWv$40CZu&r+E|A$it!U&2iaNVcshUr01JvfI;%aW8>qsm)*~WWB=mfpsR(wYJ^&FgD&S$}VpPM@v+{nuO@r>(Hn`54D17FjVkA@~rkoM!$-nB!JsG!;veTk^8#;BMyynz*(G`?Fi0<rL`xiY-?={hxG#X)Px>L{<Dw;*VPtXAV#Z%W*Zq@57BYmvi6j^?OudN6TfsL_BKiNiaUL<HG^c7ur94l-X@f46l_G6@4La72@QnXYCE{O`x<5|M>iu6p9|v4AyB&m7s9Ca(1jt14i0S=PQ-;=Iugz$W{~a!K*$nNoXccw^bd6+l$%hXz*cO0qk1Ig?`CmPj*vbTjl6qn$3Z0dMi?b4ndbTjncYiszlm{KN;fyA^?hQK$Wq>7&1BU`9DKGd(TfphH$mQs-7CdXOZZAyj_CZ-Z*IWWokqD7vOLX?At`4Lnh!(PbgqO5qRerPC`6D-VNsY%M~?$El&Oarw{Px~{*c&x3;X27|Ha!5{+#}bVgKpvtITeQ90XKF`nE{FuEeSl|3(3&um3*E9{R_`ziY*`7d57M=@&Lb;NY)xHyg`M{z`c&XwYbz>+4$=KkM8a`xghAgF69t?Tuo|=1~3x?!-iJsql9t4WAO}PR9vF#wBv2ekmJLq+=$h_Ah`Y=GII--zr)3kfhAbPy_x4B@%&R')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test__sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
