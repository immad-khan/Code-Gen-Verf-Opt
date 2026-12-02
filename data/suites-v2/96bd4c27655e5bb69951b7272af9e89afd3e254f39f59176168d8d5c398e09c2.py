
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_Of_Subarray_Prod as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~YP&A`B*$$Xm;NJTRPiI*VOOC}Hj=86CbH<$vDa1odQ%dsNMv7pEmfw(WhL<q7f29O8?x=0bvsK}_usK}_usK}_us0d*Z0G0jktN')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_Of_Subarray_Prod(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
