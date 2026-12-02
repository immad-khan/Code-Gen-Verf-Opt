
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import fib as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~X!#K6Fy$$Xm;NWJ6&5#~U`4JHC2idd0FI6#CbvIsYbh(s3Q0TC0BMHoQl2q1}o4Mj284Mjc#)mD&H=51yq5he_m34+wvvLT7^gG7>;kVN=EB9)9tBKANc2WT+Eqm%^x+v0F>2blP7g(=Q6)!^d1AmSymy&y$J;>aTIAiXR=;-a5$@Qwrygp3DFCP99oO{^#%LdFdy(;v{Axx|DOA)^d(^T{(k2oXD&+iqGLo9yF*i@U<iaH?y~6xLxzgf__4MSRF^Q~{Z~;o@V2h!RNTIZHS~#1>``r>1VS3@2RN8D`H{?Yhh+Wk!S!kYJG-vOVB<wnvV6P%10pMpoklvnN8WQ;aVat`Z!_%*ZMoVJhdcehn(IgNu8?Tr`n4%%_-J6`{iuCS#blg<q^p3?btUlQ~q)71PORgOJeyg~Z*Z=QQCWG9Z!Sn=A-5LLd<dE+n_Hfn3Xu>{?xrnkM_D&TtVIn4P{s><kk*m=K`?(pbcStXmeOd+QB$ga}xTGO`+JkQ%4|2y<SB!EERZkqTHIu}lvxV*@1KfWq#A5L@IzRyP2fAHzK')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_fib(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
