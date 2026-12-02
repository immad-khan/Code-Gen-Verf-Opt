
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import hexagonal_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`htT}YEr7zgmpRXVqs<#Zo4mmj2CL{#%*rsl_-6-lLAQ*)~<Yj5_&E<%c^yXYe5D$<MUDx{mhx{<;ag<wSy(Ul<-)qHi%t(%BK+W&>^{BIuNx92&}bIyB?vu9K)l|wVDPXCef5vJ0?n~~KBTUl}uj<B3e2kCj25NTeM4tKAY3Ms5ghve9zE-PyxPgWL$6hJNylB|PluZw3zJ^|jgpL!XP(=jcJDjD6~x2gMj<XrkB){*oOqf=DLL*T9hVr8GK=3VyV_e3+vAmrgblH-uFy)@kdW|_NBvlO9o^um(pd<y*SAXP1*>c(SHB{zfL*eEBC99LB2cx4sOdkjerI!R7Lu5{BHI?NKgH7{lfgUvpw+6{SCO40&(VHXn7LIN$6(**gvk$Np*-XHI2PkrE<O_Y;B&e$B~G=jfxpp_-aq@Sb>GF?Wp3-a4a(h7OGi6j7d+d$F_scxisj5r^?J|XT+K4dBt6DQW7TwU&k7bS%Pw9Yd2)svuom4GKSR5bv3-AYx(=oK8N?j?{3&$8%#7#wlaIzdQHJ4rj_Lpg~X;;@jIl<TmHx@*yE)K5G0fWK5wl^<fOC#ixw(~%TIg1l27<XtV@AN-eztl`@mLe3)(Nj0QbPtpUqRzow#aL#`((rZgX3Rmdljmq=qc^r^Gys{H=&p<1ia2mR=bn=_Q<-F5+$R0BZwiIcjeMu?I^U+`zIm6)GKC0?ao=YW3H>B1@QU@6}(aL$4aAfkQn9vLk(>IOeWgcrbN3UFSH3@R$5zf&e#8}Rv>S;g8QAmZC!~&V&?$%7m=3o?gl%)t&(HyGELC|ncC3600DaV-!*_=blVecSuLE=V|oe(?AImpleovIn98ortor+OZ24N=Z7eA7EN@l7QQs%9)HQMCo3vmjmdA6Vs!L;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_hexagonal_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
