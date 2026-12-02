
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import next_smallest_palindrome as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UF*G@t~5Qag)UWie#U>8MWVga#xVT{*SY*7L0v7yI?uf?VJJ_S#(Z{ZnYWZds&PWbcBH#;-C6dj+>H&$8ndmnQy;nE8mzl!r6@IpLTR!m;Pr}7w|1i#LDEO_CoP*&VJ@l<F}4xUEwR4R`f5+$Iso{`leo}kWZ6QxRLz1Uff3*`aiuyCq1=N?&iP@ZhX3`&^LoLhJXq~M_TI5<y4j5T`l{US$o?=g{UwP#VnnkL_%`huiR>a00iaisxMuRVQsbu(;tVdia)^NQ-d;PgP*mvEpt*Wko3!#8-6;z?-o5Y8-j)lF*76*y_}{JYPW@I<g3ftq$*D`Rua5_XY=ryKK$qW5>4XAGS#qt>iFpHg90ze*$T)J<un3+HKqCxOYwp>%@N0L~1uI*_#|%DPs<w#WIvd`2;!l+7vq_`i!4%y0y|xInElaCYrl&N==8Qs^QN@;Itz;W<S0X3Tj9=gEL`1kN#(Y3%F5zERF6$ftN;X?V7=<yGur3!V@<J+W(*4rg-OvkA_XC<U#wf;{!t`wz;NYR3')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_next_smallest_palindrome(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
