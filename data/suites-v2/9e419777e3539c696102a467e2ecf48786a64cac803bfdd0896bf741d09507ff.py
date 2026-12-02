
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import smallest_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}42yG{Z@6op;b1*9SI3pTMZMhiD47A9C3VyA_Tb{1G!5EEPd1!HBwALuvm85$ZJW45-nkioFy%suDM*j#0~bMCpXGt2y{(P(U@^XB5ud3#~1o-ymjm}k|tF_#N7X)Vmr$~9d*sS;yS;b1;YmVi6P>>6{hdRBWGGf7s)MNg!W4pp~y7>Mxo<3IlqFD)3tk`dz&5`|5hdC6dHMv3quFfGYO4HirxQ&S+&C<W=70<IcOt?y}wm&v1AV_0$hAT*b;i_owPLJV!|3K@~{(rVHHSZp=IO(b>7wUG^{I*<mGP2<`E)eq_dNhWpK1Pc>%EuzS|J63f7%~C*@tVfP(TDv9~E0c%)1Rejx1=O(OcC3)(K-i2`Q!6R0K9&a`Ra@z%gYS%4)vxog2(o{m!N4^K)j{he52;fc7M4=di)@B0R;G<A!1sn0Pj!{MUL(<-Qk?4mrg0_hvTWmyBaxEya#mOELWnpdBY6T$`e40AZh}s&(H0k&E8Q}(l^yw=Kg~ohTG~nVh9O>sTc^0C3#zHTqLEl?g4GKTWC76Rp1G|8{X$g_sxEyaApUXl&<3tVbL>?<3}FS+vJ+l{*izcP&C_o2VQsVvqaWF9^iB|W{g8rtx;3hUI0}&0-!VWS8|YHds37g8ue5P0!ahd6MaV(%7D@tIktkFu|5bQ7|LAuD(aPL)MfH@Kct3i`ZqxA|3KsN5l<b84^=Kzg-b*$ZD6=!>pM%GT`Rm)oY<%~=aX)?9IvhV=pX?t`&t~I~m%W?suhZG&)<5+d-0p>)^B+bq2dM')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_smallest_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
