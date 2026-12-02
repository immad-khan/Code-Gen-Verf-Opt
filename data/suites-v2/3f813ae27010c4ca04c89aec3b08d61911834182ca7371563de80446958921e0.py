
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sequence as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${TbNl%nf5d6kbK?P<3HG&A35E!=Ej0y=T!y@8=1V#qqfyD)$7n6@89^BzqaN^2=UB!dTiQmADsPGK%0}u#bkq~RTFGW&x*Q>7XnOT47I8MaB?(_cG^MJD+be=G$06u2?9=K<ic?xJG#%y^-=Fmq>u*!pjB4X~Q0*?8)mh+!^|ILHKQL3r0^*N?%nwT$R9@FuinAohx>}(M888z)((*T|OtYekK5F8$|!>CkFyII*hLlPI5c>=i2NyMSC%kJvbObu#+JILk-XVW4XdleAmw*r`8pC?GD*WV%IFlB6?%PCA04!g;r9YIYg*L;#0Tm0Lt<eE)ne83skt4Zr5V}}8^Sf^HXeNdNDpk}W@*ETB;01~YH7CIqL<C>b{hRo1r0CC=Xnd*8C<p4WeQHhnSu4UA;@#VgOPLLgr0-CrhCii8U)wMhX#Mtv7;AU3N@-poeK!CgY;W^FBBS4awG1T-hGXy5XObM9B{CZO5oR)8yR`s2ckG=onz5iBM_YoNu@h<+#Pro(FGd>bFhhNXbTYLOgO8Hrm8?@&DS>KnrfYYqprgUnsi+jA&h`Q%Icphh+i0rb(D(7D^A6o$kam^$WyGV(-_#JTlT(gKtQ+%s&y#9bauc~kBYSeU6&G7*4D^~t0yX<v9m}?eL)5<k3<OYxJW-BL@!)lqTnU~7ukGiNS<a3EHDyfv`lui|DI(R$za5%xY(FcgK=WTVXmjMOb)eD^&Fh@pwpMw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sequence(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
