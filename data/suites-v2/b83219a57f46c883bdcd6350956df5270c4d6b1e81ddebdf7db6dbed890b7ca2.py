
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import circle_circumference as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`hueN4=890%}|lDfE%6w=y^u9Ebir_-~$9<ETA9#r(ebuoG9BoE2MT45tIw905LB#&iGL!Me5<}ssXwQ`kT9-3CuJd8d!dVl`8w%6YG>HGP7zQ6mmWr{>1>Dab0BYy<bkq>o>SFChf){+4Ee>H;oLk&r-=7p$!+If$vCLl;6QkS%xjrsgNE^t%>N#7JVcYopPPa0`ke7BFO>R(N3)C{8BbpMaJ{rua(q$z{Orr)^wk(y*_<_laGkv^yotLSAaOrZ`A4w>g9zDq`5ZlwJ&a}*ZFIXHuiDir*YihFp4$&_ul`t-JsJPBD}%F4n`^K?9Gfhn#;)`zmgNBerZc-ED&zQJ!24pweP)|;|*9gkI=JUfZ9ec44OGwKu3#RAeo*L~{@{ZK)0C#}lJbuV9w-h`>7CvGYGmHDfn=GbonG>UY{vMws?bUrkaG;my6YL|?u3+XF6w_Q70H$f$&^1eSO+YZH{w-D;B^4#3=0p6P>WknrdA0;VLkzGvL-V}xNAkR*utoBTU(C|AJSue_FJDk7Q!LuHejn_8Y&3?h=u!OW`uAyweXctt8Te1_n6x(FkWu%kCsx1wkGmRnj^QamguPlH%k}987yl?5+0JXx*(x4NtHx+amsYX;%wa%PnBS_!r?i9Y-%+4E2I<R=C`|xFU22awv$FhF8m1?0*nEFQOe9~Eyx=IFf*fv$TJFKoVPR6qHNU!z#U)P;yb)!i?)czdv(3(|nKwV5nBd2XTTBsX`_%^+;dDg{p%$L;-C!O80zBF9IrX$4}*e;UL#U7kNp}$d&3ZuXCGnip-(WqdJ=Qte|LiNvaezk6xSBRr*^>X=ZtEszDA(`}kk$2hUAe=!6Bh9{VQ+uyw2XrRpuo}98RI>Hs1^aeZcO~i8()~qVXIR~Zq-KTIl3I5*$#~ocR>7N8dc*8(aM~91=BeM1_JB(}?`;*P!~R<;sZ&jxwo$wnYL6!?8#*0NKn64sH;SFi0KZ&Ps2E)=gC>x!P#<qRmB%W~z#P~lQ}6_^`w*u81$S%O@`H7}$pBs8O{xjkzZrz?@xS<VLPeu*5w=Ym()Q-$2Tz*TKz&J%v|hXt<CqIokQ!HRe|fcYJJbgiupvQ)-(OVFMCjjdCymN}^OMa&R*ed2qS1E?+nby;y2L@}u#=r(EH>{7O(*TV>69M2fmN_2y(F&8`xKuE4Zt?@peC4^5}JYMjn%aq`RLsp)#EJwqzRD!1wSLNIs')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_circle_circumference(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
