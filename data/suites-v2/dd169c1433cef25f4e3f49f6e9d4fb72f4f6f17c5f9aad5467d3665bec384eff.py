
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_specialchar as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~c%+inv_G}MXHkO(1C8a1J1iVzpEU3q=ak*XqrprLA%DwLGIE$bzAvAr;BM6p!y(x*y1^r1fof8wW}GqXE;cD-wIF^sIe&6zXjei^?H7Zw(7mfoMi+xXhv>rpotioQEMeCZzgme`ZQp>zj>-tf?TwPQGlzW^|}<m<f{@2V@F2+!&WUp&PZcmf`Dz=x*>;tO0Xq#t$%uB9H`Zf~Hzg8mBXk-jEa9jhv8R$VmgCcZ!wYEXv;G!4YVhuvN%@aKxqACCN?=ZjapQCAFJ_D8+veP4vnUC$3~u`?2GKMX|I4U<VP7!2Id67H}g!eHQwPB02>jTP|cLW~s%E5r*yV+Gh50bvEinoMe}0EiU`D-hO1R-2ApwQF|WYFJIHCEC`u?No&0*iIGa5+<PqZP*5<0*(Vt)vW*dUQdQ2(eDj?TkQK@fW*^_r8##sSBfW>7_tSjBQ=Z$35NaGv0x%}K(hcEUG$<@b~QVS8J9Q#Q0O#_0wHv<L=2U;g%C<PG}O%%iH>L}Qq+)$JQ&bZtSubl+n}~WLE=z17ZQEYP`j(4G0;=2861X|Z+`Uq{lK>ESApzzY#Jj!9HA*&mQ$@o^MsJ*)!JwtQ1CT_=e$~K*|xxoz{l}<$P5Gftz)TCtsz{!(WK{ATOqKw>7{}odQG*47X+c_R$G7Drc1?OyOr@<g(lZ^k*Hf!&I<+po6!4iL7u~#*|5co%ubt`RcL6md5fD<#-NH#iV1FWH$XG+y`I|_Ue}ebH}YjDy1w*j4x%|o=78qR`bDBdT@B93=do|fb<X6K89IuUbY+H;GFqCHHMjChzR5~#H1>F9+Dvwi?aVADrX6|b*pAGDO`a1^KHC||O~%aRtovO4wAUN{@#iCXiF3IenTCE~98OjvMM>0@yv)}KrD<)f`T7=0-wdKi>yt%_6!J=n)_tEoDvey_6KjOTk4d`5rxq3T4Nm2aeZR=-2)!Lf>g{mItjno57DmeNB=SX?Z}I(?ynqP!juUVv5mS!6?qv+NK$3S7N#+>zUdEzl3wykk&R|X|g>9u%n3I>oCd-i*ONVn`?r8RFoc#@zNWx4e!ThkH@<W(O5X`sQ$B$t{9mLwl4`Rbq6nl5ZlP%80gNT-34vzjHqAr-9r;p3H-tsMV2UghaDviu9NHKi#j8x-uXgaa_5S@7^rO<}P<8}l2ea7Q(FZn|%WE1(i>Rh3n(>3Qoe%Lx;!el;rkRR<%m{9YA<fDVpfxMH7+i~7r&gS8*g6OPB-6{yosW7pkt-y$}mJ(x$b}jK8E9oL9$i!RHd#2K<q$`~u6L<BBymDu}r0H5p({%sHp_Z!t8R7Q+k;AQOA3hv%Hw#OZ3N;M{B}!62mWbOD<8`v6x*WO7tzi|VQddEp8ZMMgT?g@GRapr&l)t2mD9QlzprXB*S*vl3_?Cn6yw@eWWGVSqj=YkWe`8nA&BK+vJRApunfbVceVqI)RYd5Nq#WmWPS)9G5+v|>I!biikI|ckG2(f*r(rg`JGl*Nl--?~9qJ;Arh`|gb`sNSHWGo+OIBi&vSv)WT>d4bQhHqQmmL*ji%HY~M<DZpBFL2Iin0ruE;G1FHzFUL>Jc^~2P|p~#@CJaD&ZG*8`q61>xlm0mSgz1bNB9J+2caHNUojrs!%@TFv}k8fSGT=g<G9=wc>V6yHc_yakk<%O|LQg?dOz5#XW9b$&piI?B~=+#l3J|-7%vjTJA(m-U}|bOS~d(XG`KsynJaF)WqY9QPGqHOl6T5&Ehz6ri`+T0k(-?WelxNZmd+$O}mPvCLqT}%*vbESfltevpK%0%{7iFN9d8qYt6{;C>-!N;Ep*(cl0eqaw?hE8!DOC8`E8iQyj<Y;LM6+sxn&SWzl5m(E;Uxzqt0_&gVq#lm}+U{@>2$MDLWRZ&M}u8n1ZOn<-Nb%vID`LBE$YoCt-=%WwXY&ePyrckF3%T6dt>p5B~ZpQqE{o6~D>E;^f(2f97_o16Qyf;{+9&f=dH<kpXRL|;NP#0v{aOPZRcG@Mm*usmH^RBI75Odm5(*Br^A^JHD?Ulm7D?g`~TTpwT0Y?#<|I{E2ogC#)xpHQ)(-tf~YHwiK?PQs=xPETsZFHXX!+45Ajyq@{HNu|H_%>PX3wAY}z1Fx(&U+wIZ<>}JrUv7P0IYk8<o6445$^Q(;&U(?mL#<=yr}UpfbkvK1?LT7We+bou1p')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_specialchar(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
