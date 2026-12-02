
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import catalan_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~W}%D}*&$$Xm;NWJ6&5}9)x85rDPBAg(Re?mwi>>!b~j7TC3AOggKi4<|d2)G(1kO&X52s4OaMG^@?)xiQH_>e^0P~?mFLGoJ2I@mx&3$hwE47YNCM5eJKsbN9)VG$EXC~$*B7Cl800eK~}M~4|9!V41l63UGb0l6@<_T6NJ$--bKoY!D*0|1q<MH>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_catalan_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
