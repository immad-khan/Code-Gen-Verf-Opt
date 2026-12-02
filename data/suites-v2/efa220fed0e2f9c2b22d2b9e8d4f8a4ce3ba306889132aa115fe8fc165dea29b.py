
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import first_Digit as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|Gz$5H}85FG?W(VGbc^<b4%deX8C2Xnw2t3<^B>PgEJR}Yr{i~nNInJ<`6FuOe}H9N0oFAcnze*Io|?~>gXLNxfZKIcR3QlM|~KV<93i87!eve*e3zm5n(3N>Vh62ABLQ^(PmPr6QmPPhqoCtB(clVLZH`r$$p&(|MMrpV;E=6TfFmF0{Wg*f<Sgse-CET1*&+(XBO2jeH_Oy*G+A|}r*&m+evgmh$r@?$zOW+IC5&cdjsP^Tl4z&Oe>-dh-}Oh+<Bh|6^vkSVA^J@a!@kZWeP((~XkmotmjY4BPJ^B^60)@?YoFwamZFmFG4Xne9T4YQs3V7F<6oz#hid68~+>qwM!AK=_)g8w0xy=3yK>>xWsl|8E?>#!3Gpl<{2L}1&JupOi#-#Wo(OLwTS%-4}PY)cHPR{%0ZNLoi$!9{}YT!`)5An<hovH}&#VY1}?*yDZm&Td${IX88;fbA}wys<2^FxfKb+a`FJH?x#!xAQj8M?POHGhT)orJ$oknE!ySW(_6E?Pma#&9O6nW&6_sPe-#bpSB*T&<jY7Fy8K}8(B*?`XIj_kVaF7Vmz`iR-4^aHr-yEz*#3$t<CxP0m@c})c')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_first_Digit(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
