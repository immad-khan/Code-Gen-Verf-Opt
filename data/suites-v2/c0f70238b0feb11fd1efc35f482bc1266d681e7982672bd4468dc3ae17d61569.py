
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import heap_sort as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1FdJr2S!42EHow)~2Jgv89m71&r<n3=f6$8mFl-h#fVTp@7+Bri{*FSg_SHnU5WN8Rz7ceLEv3L2Qe3=-5ZhAEi0X#tdo4lzKKhz>D8%u^|5z}<f>!%uLABRpXRH+ayr<aYHAZDH*XJ#^>*JJ`eK`>%S~Bl#X>!Tuo)`!+vYniEMRkwg+nB$51al1uUdJ%<Tf')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_heap_sort(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
