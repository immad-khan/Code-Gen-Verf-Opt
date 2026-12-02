
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import prime_fib as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Y<!@$6x$$Xm;NWBCTOhCd7DpJG@5@ALbVFih>B8j|Y0TH~&YS=*{k;rP;K*URA5s;cpTQ(#S4v@&ld?XQ0kjT~>><AGqkjT=R*CgR0+(04+<idw4MoCNvl^}n;0Xc0YPixIl6=rTX0J&N%=l')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_prime_fib(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
