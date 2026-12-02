
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|GzJ5Iwu6bvzISge&BpCE-Hk}u#3aD%k2lQt4(rN{}krQ?rZBo8~xBPm{-(Rg;=n`h^=U#(W#>a?D}@|~4xE=Mbm3w&+Gu8wsHcUFSIp@dh4L@P}JpMT`5zi|GZKgVQnTe1@s5;>b-?Fe=(wQIm#$!<|pyA|zUky?(7B2v>WfIAdr>!@JaaT0tsdg3G1U<W0N_{NZpuv@T6JGut*mu0E!4SXl@tyw1ABJ1NcAC}Yd$9y=Cs`s5}3=P<gu<icCYpLBY!((kcHmn_C@LfbY5$REqIQb__W9LuNMsm#77+~V?R*F>qYBqj4!DmO<8AU|*JNXe~)GUG>cARLJwSOcw{(QwV(JreC29X@MqcdqQtWR35ILjp3J?$rV*$O-QGim$@jySTMcitMZ6OkU;<Rrk3zBP5QktV>}qd!4yekAkoeM@$jtxsA&mvrO+b}caCXAxb93Gg88=&NA2AcyDTxy%o~!Fa*9rZb>W^Lr>wvL};hV=JA1Zgn#HT~64OAn+sxM>qL=4>pO^zV84h1V1fVW<7Ec_6|yGf$f(3Vxj#2SU_6_')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
