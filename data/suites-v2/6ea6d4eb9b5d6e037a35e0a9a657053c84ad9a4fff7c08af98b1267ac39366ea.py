
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sumofFactors as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UGJ5N+m6ov0_1x8~e3J9XHf)Qe3XoymvBj^YyiNeUkio(}H1Tw#Xida}spooHzhWG=ltfrvwKak+4_&B@-!54{%cijZen!B1s^3C3B?|sfbmxV#k^XmMCSn$Ulfm8*O+9f9;^-PK&aVB>l9uf1|_q@zOCO;EVGC3BDke23>d}8lH#yRFo;B3D6M1BR%=1+pirNGBjPgXecRr<Lctz}Zk>K{4m2+Ej8af;bStv6{Rzh$l^WaWy9JPRf@+4%xD*F7(qbw&D_lJof_Q?#Pz<iFE<B%S~J6Y-b`dzo>)r1F2aQlmYru~X{EQ+VX8^DxVpIax?qE8^286MjV2=svpd`;d8#`4IK7X-Jl1a`4IWiEl-3#ommbxUG;oc#gT!voRObB{4s+0q@R`PdB8OW8O>8J>s((?lGO1t%RK8tYgyiej!Gj@f1vbE0L@6t~!y`z+?b2NF?KfoM7h{vQ2;GoKH!I$Auh#<dFx_m`op}hzVx5hnTd0yk?)Hz->$tkXr7!Ieh26WsYph8=l4{ylVFyS;T!^ryaB9GFP!o5#Mcmk6;t*2G?4XZMh+LdQoohHsmck56PXDL8_UQO3%L3x`y)^ovU;)g_3nvNT2v5;j{d>#>Lb~%m#L~pT4KIPGZi7-=AEGBTaG|1<0D>tnYHCYqF~krB;VH--1kY%#6H(bxh$k5_uW!&zSp?m<!@OEY;V2><0d~{Rc6RY)}')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sumofFactors(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
