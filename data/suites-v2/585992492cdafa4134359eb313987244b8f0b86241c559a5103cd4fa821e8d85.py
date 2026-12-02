
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import odd_num_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U_c}UY?7{GD2xx=YD+~Ks%V{WGFAe-8um1b_%w6*dm=hT(gN)4A~2Ni)=loU}!MMTjF{SgsFN&gfjLR8S5K~O~5C1qAnM0<qiectMyckto+Jim7b8)^y*3riOb2|_Q!LO7O&4hM=TbOde)ISB``L~#N~FoK&3!k(ar7xBM)g3|x?j5jx}oD_zRX4oUH>@E!_cc5o)k_g1)64>yqnl_aFb+2J3&JDy^r*U%&(CZYvHtsp&ckH>tZ79OBH~Y7r+faZmsu&S+8|I_$t32Tok;`Cn(S89*K9>2Gp4nWPhn{EdjN^PE`e5}1y@VXzaA4;%A&DI1@MG>)^Kf>aWyfZ&oQwWxMT3v?Ty*1xJ!zar!e-Z9Dajlxw|Y$TxpEQuv$o2`+-+Uxy9$gE+@50e^Lo9L^B8#IOGy<;36^~c0hx?E2Yrj;tctry0&KX`d_0_q8bqC3NX=}JMg3`8nJmU_+rnm+a8FS|xmRW<nFw-5WmhvXf%tmfikK)tl%Fj$<;DF+WckH0<VGlewL59njitNnlrDnGL?{z4wu_lmV!2x8E>=?+1!c1~iev?rPdh$%ROHc6mdLsLC_v_>#*?IhG}U)$m}o%mAKOSxI>@<Py`G5;<Z9hJ1Cu0>Bz3)nNgdv*Q|WIo(Y8rYt{IjXnal#YGS(ktq6NA1;RsDl0P#NP7cyCb`|sHv`MFP02jxTg0Le^{AJO3fCaZ8ZCAoEykxCD`M?8`tCtrzv(fP82`}F+ietnlKj@*ZS)O*0EB~ON%BnQ_^nbc!x)sCelQdxzb+wsMtA-BSY*Dq#7Gf4q?bz3NBG8tsIt}T)MTZ?d;*{_pC(zaA6_2=W2OqOA($!x3U${A2zKKH$bNi~)Vr+2N6$|+E`v`<Z8Qi|o**7O|icN-6-t+jx@(=3p&lh@o#mgB6U=6#itW;3CD@NrualWdUF*ZV4%RN(Amm#IZTvlb{9^mRuvnGPbnbRdUG8P4jqHyWd9wg$bXyh9pGUW;C9Pe?V8H=vh0>enTao8gJUk7s2}>>#5%2lJVf<LoVWnUK4`9?I^lpClO|8KXm4Od4_aP3fmXGnKJW9vqk@U=jy%$o`zf0LPQuPJ!bO)kC-1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_odd_num_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
