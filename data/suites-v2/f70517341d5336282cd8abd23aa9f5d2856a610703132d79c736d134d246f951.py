
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_Set_Bits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UFM@|Dl5Jkrs8!#pbBoK(D$vK&5z~pRLkh3&fABP*k6?}rZ069&KWK`X6(=&eh^(%CZ%dX=%*+@C$KfJIU@>ZyjsDG3qn#6^K6>)!`9&=u^CeE`@Y85FO9tF?Q>X4|@n*4}klg_#%hxTy4eNCxBlP`&C)FkXXmol0}Bv+kw&ZD1C+u2)$=0h~CTC;3xycHpOF5aq;m?mp*ez%?7sNF>{Ok<*fg?Ufw$X)<hu%q0V<Z9EJ4Mg35%nM2AdeW8S-}y~$$GES!ohvXkXE-Z|F|j$(<Tbgr>v3OkgPZo`gCFL^s?pb_-Itq?{n2;fU7((GkSp|chE3Q)_8LTOBPt0^ukBM}Uny)|6?QCxs8jT{gL-zM$${J=Y7bqU*c$f*U)&LVW<aLklf;HkBdUnr??8GGbq_LV_Z2LY*=Y+ZOrgR_WIsl(3C#HcJCFZ5Zwx;DAp6KZfLx={41tWp`4FTJH3z$4e5b>3?to7_GzTEvAYGVGJxC{d&%$Tqzn(wExKeE')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_Set_Bits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
