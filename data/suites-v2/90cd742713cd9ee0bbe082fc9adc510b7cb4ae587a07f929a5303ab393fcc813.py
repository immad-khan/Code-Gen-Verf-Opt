
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_perfect_square as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sM$4&xK6owg5Q5SZqWkr!!AhAUqw-zjkiFM;7E)09a^Vkp-@CDqu(-n#P>((x197kc!7YC9{e!e;7Kle=e(BttWy=Be%QC-%d>kSpPj&xIXgWZB1NoI783ue5Vrs=R~>R2fM-G<Lmm-~+?M_FOnraEY|4m11v^@&;^$eu@r7-|io)~Ae9Y1zN-_*$0#+db4>dZ^1zjha+y2~%5<D(%$S#r!U$3%hFL(;;%LBIXT#cEDaSqpN?}Yc8G!Fs(0S=m*PT<~j5+gFeo|*1&?ud5xR_$<!?3^2iwk3n6X~H!+7NtGF{Ax9<I$eT#@*l-qB_<({b+JxeDl0G7ah7U5(B-L6ATp?VlDhf$$|%{;?Y3s9#}C)kmn322-^rd9S}Z;|G*qZN3Xgo`TJ1lR&xM6eq#h)W<Y#P<kWTf|Mo5w`_3hAbu28wI-u>jAq#^%AQ0%IT>vR1&>JpiJcK!_80Q$xWzvsWR>8vj7i%um`YhuxGF#uqT^+12w;`nE')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_perfect_square(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
