
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import rearrange_bigger as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`&KO-~b10NkYo+EPq7fM^vZ(S!;u_z`W3A6OI(6k|loM~o5=#5M7<Cy(Cz9VVc)Eoh6N60RC<5^mbYi^OCP7;YL*yg9JWTxK)#=FOY;k*z(kEGr(U+2-R#0qq7x_LYc%TRxiuJfm@^^7u!_A9tFo_J6liT&>gC8^fG`27D!C+)kSTUuly0?<Bh_Y}qhp-GHxzkrv~$xA6R7PXwNm>}i40&q@?Znw3T<c~;&d`3om6LD^wt5z0?iT9GqMIbJ_tl+QZ>IL{}%f}BmxDMR^2ig!_NX#jASGYUBST|WEQP=1l(9R^(HE~fzxSV;ngSh>V2I|1x4%R8I~JmMLR(lsdaU!hf<TlI;1N?4PyGs1c$H;7(2?iB;v<X)39KQHVE;10X517`V*8?Z)-U&#mD(>CAJH3RN#&gqhMnx(ak#3UuU32|Q$HVAmgjV#PR!HtS&^qJpM3CdUQ7?2JhG5(v!@5!n&;{F8pUv?h_+~-yY&}y9TA`KYhQ^{bnPgxm}RU3q*09V<4OvZ0W#}faQyi?+|nYlR`>kxKUG8gb}xA@)0#XStjal@?4U*mt9cL;Ef-JPiOf|U!>v|Cm?E-WO@=d$iRdT;Q5VHG#{onJ@+N`(|x_U`sbVi}1ml<3NP@+@H!!otFIPX`h85+|?+cxs(k')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_rearrange_bigger(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
