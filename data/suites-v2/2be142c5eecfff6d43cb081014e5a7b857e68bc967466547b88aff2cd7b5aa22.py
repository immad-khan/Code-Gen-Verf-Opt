
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_substring as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02yO>@&Q5KR-?Nn0|s3@N7`nBf5Y4>INM9)Oc<GNl74Lxve<^i$hEgCyJfT7BA5;F379q$jO*-@a9z?q{>vyT#L-e0?d&2VNX@Uvb&|K<#&2{`q$Qdxy)r!*2J0tDgt-aJRz?@~YlO4{F+N?4W{v3aA+yrA$Pd9%t%rGOR&bA6z1}u@H@iN<8D${^s`Mr(d6M`-WPdy4B%vMLPn(73oPkOYI8_rj9h{NMaW8<mq=YJVAWce~DUR!O$UW$-*XagZ(xprfZdBVM_#4N^qC_-AFw3s20#9;rnA=d?~$eEkp2Cw_3-(;276V^CG{Hkj)<P3=Jlw#)@!3gS~yr(c<cq4n3+lxcdmeWkNvJmXzLNkEF1yCi&T?1bQO_K~Uq_TW})i<3d6r4*;R03(y<kj$=5dpipWAgtC(~dFL4ZAyu$vZj8oE6(J{GtTH3}*vxinQrc-+Xhp#zaPlxhfk{{beaW8W;1sH0_*(M~s>@qWo!H#R2Ipth$Y`5)x`z3VTZ81K-ijIk5N~?JmUL}ygKDOIt*jOJpJL5Si#E2_DtSPYMyBp#o%CDXDa~^L!ak$T#yl0|^63s4h<k_1{TC$77FByw`KZ%mI~}&Gqyd}LjLI_nDU!`rqvP-W{>Hpe`;hUm>QoUn>My)ZCEET2&H|yp&Ss5<HOez2gynP8A@O?NiK<3bR^j|NI%o|#YL%_hkeG9P)!|XTEx7baw3S!=Q!flB<q?0fw*{ZK+*m6?78AAnWh}PD7@c_1rStg69%T3gj!Te~KNwidJEeo^O5Klp(HUBw#Y!w50TDM!)9#P>G!x@_iF5;`3~5^r!_9Fv6{?(E_GEa~hc>^_a+Q$<F@DY*oTaFuFTJ}okfELzeFs$aw?hpAp3&lKGQ{W$Y#vX{J1&fXg4obeij*<Se+z9KsccHc!&?Oe`FPk*#B-T+;O_HOqP89++<=2kf;<;3(U)l<<w1wa98b5YU-z3b!(<se#rRDw&bRb<JVCXt2&iSEuXe{rR`PfX7d9?QV)Oh>=Nj=RAYBR{Apv_d>qcqa_s!ZJlX<KDzeTS5Cca^{RGD<K;wWFwhCFEhqw}=$x_0z!7qiQA(o0Z8qocWslbmIWQ<T^W$L;nnaxRtx')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_substring(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
