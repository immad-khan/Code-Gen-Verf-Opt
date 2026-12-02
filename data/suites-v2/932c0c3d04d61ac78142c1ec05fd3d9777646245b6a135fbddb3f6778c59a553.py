
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Parity as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$?IZFdU7)`P{Ow@QH2v&laD2SzvM`Ieb5CVc#IvofW0ZZ{e*sDllYh_{SZRZ^oqekpjqlvfXT6YIGJI_hRY+%C2eDi(peecc0rc5T2SBja{Ke<X>d_FyLsEfZ4xnR%4M&v_L6l2c<nNGG!P*Rusra-gP$Ovkc>E~H#@ed_OCMMTL<82lu!>um)S%v<>!*kO!<B9Ip9(gbtaE`5Z?K!ZPxk#-70`jS1HCRb3I=_*1#xe@oSw=p@l@s9d11_4^UJBP2%+L%|)B0q~;V&yJJKEJEnk+elu6Z`1T0Ky$43zIsU&ECto4+K|MXux+r^{ko&G{>V{tBTVt>D}va6<*`eY1Py9HK2a=Y|eB$UNW_u?iK5a{2ipzA?Jhz%BIvgHzDct$XlawX`WdqVgdt+lOp}Z~EA-w2%Hpgxc8vdmThxi26ZgmwxX`-6pvf6zPDe?0`PUEE949x(+~<EM#uN1mJ}ryD)bRtxe>8I`1cREqQ}(8-V!&_VxiuJz&njxd@y~L$m<V4Mf*4m0obd3&+(i@;Bw0{PU_@0)qyqzX%MLx%bB`aGG&03{{>XS_iII9G|S{{*gG$rW0J-2(DOyu6NKi279mE8{iQ6hoqp^Jk+}7-t^S3(|!O{R(ER')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Parity(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
