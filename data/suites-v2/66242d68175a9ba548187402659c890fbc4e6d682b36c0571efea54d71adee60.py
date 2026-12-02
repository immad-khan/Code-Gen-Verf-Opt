
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_first_occurrence as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SA+i`<H48+IT7&9p(jid=zkYBg!3g{w0CV);_X_X%t4?3M5tCe_vcU||{zsvITd@N#KpXTc#Uj3h#Z|hTCpYE#|*T1)2Y$}&Ue4P!wHbcEIwAuI-S7~E6v>lU%hTU2v4Q(%`v!RO&s5`%t!J6XZtY0Dp&P?TRyu}{sLolq$`;%4O#K?Q03uWn7#}%krA}x@yiTAY_`h$%WaAPs95Ecfq@*HNW6kawxtvwTFvI?a-QFv_}_K?NJX1O99zGo7ig^)%_lb`0Kh}ZI8XVC&oH3R_6<et?2U!+qS+@7yvI@cZ*g#nJJHc)7nd&7p-f_&ZhDA<IpobCjo)j|7AhLC|}-~oCXG6jcTuDC?XLrMTRZffpzGEDuTe1$*+_I<k3Bd@sxasZ&CL=Z3%kK+@ZM6`p5yhzWq7cfc>z}B?@z<!s6^@ULayjh1d6td&MB4_AXSiZ!eW`uHy^HZ+b(%<qlITP%sZ#sY&qQxIe94C2m$gi9p>BqZ&!CU9TT692rKHOX+b^{+t;j{|Jyj6sdh~4oN?~#WPMT2WA*K?_@D9n3<dkrx^I)G!sM{de`Wa3XXP%L5;_6inOD{+KJ0Lq(r;U|REe?EVNOb(Ny`LeM}eO=AR-Ux68(^VMzF2DLaR$|9R)z4g~>8Ex&rUqC)$`TbV')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_first_occurrence(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
