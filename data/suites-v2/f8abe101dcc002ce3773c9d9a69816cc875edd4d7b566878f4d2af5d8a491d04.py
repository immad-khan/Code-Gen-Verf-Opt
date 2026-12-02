
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`(z*HRQw6a~;3hAbIDMI?hD2qFri<S^tQIZ0B~0pwx6fdAwXMTznWPEm!`>!rI^?cL}0?Y<|+p-`wHauQD5&ZCJ-G<vT`Xe@DA_^%LIm@I=V6Fo#<f{Oi#1hWS;i%}(NLLF!TO`#R^8D*g&RD~MRJJgS+(K1>?>3o;pe3zFrzoHlD8=66Vr~$R3(V*g~!9N{Ora6ML(InbMNoWbxqfYc3rJ+^Si<;SytG`8qs1EI+Su~Dv(K@O{)#x#*Koh7C<)H5<g62>vdcqkz=L{~={D@M}1}Z?Fo_X{J#ZWmaL!VF$d$?c^J7kw+TTCgTc}4Rn%>^`s+R!#L&zRXlvj@FK?@=o=ubDYa^BK)wH1lb0qEhq$y+V1Y3w5Id-sOgO*(du+c1ZR&n8i-fEzkX6^`kre1HDLGga')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
