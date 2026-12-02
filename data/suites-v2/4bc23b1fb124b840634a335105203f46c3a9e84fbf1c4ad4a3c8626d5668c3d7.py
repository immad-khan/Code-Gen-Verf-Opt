
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import differ_At_One_Bit_Pos as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rjyG{a85Zx8u1`OHo0VX8G5?lM*V&ZnTT5MynKV!mT=dak903W~?Y_#NIq2ishx$K@9ngLE`&Yd~)V39{rblqAU_>ZzJ=FFSa1?W=DsW)y1!5lWBTpY?41s;isn^4{n(<ZM-pl*{ZTW`19@|<3L6t5n6&AeAO@ur4)(}$C6^m6rHL!UQq-wKL8#<yAQO`TUaB)5aWtmuVnPpW(9In_L|H5Qg0d5KYh2`S-2wtKkv#qv*}0eL}*HN6N4XBH|5LaH(4B~oQ~RCZwlS5_R*kDFfQucX?cR3%2y10ua30_RoH^NZvCka`hKBcU-&$_w2l2@%7o=KY|M5=Wj*NgVDY0#%JeOWz5Fs@4*O-h(jZf@mi2tNfw7FieT@LbQTLw(LHY9fwU*UIWStP2;&A8v1N%X0^H|{NlvUy)c(g1_EIX&COs|lVdLcjLM6-HdaCxq*e4qQ+piIoK9^e&MTD-3GZ!(R%UXP64)WW0Jw7VCgjpxKK>iWaz`*v&h8A~zLq&*py36nvgL6dn~tDpR<XPY^lF~wO<|o={}H@CYjY2(0i2p?Q|ck`nQFsrp%&)H!PH)fy)6)hyDHLUU(IO)jmjPiJ0vcN;f>0c_HRRI)cVM!QQ5mN_iEbKbTyXt`fmb#>iz+A(x=4')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_differ_At_One_Bit_Pos(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
