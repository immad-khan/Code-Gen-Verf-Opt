
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Odd_Pair as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?ROOD$x3{4%|`ND0c1%j@#nv2XOdV=ZF*PR0t-p;;FBN-CIZzwq%#g0kp@sXk^ef(anR<G-i=JxZeyA4wu+AwUw5I#&_Zo?R#`rGi9<b%K%M8~MK4NpN}T4nh|5}A(on(HJwYsS|hy=JLsW}k-q_Z}(Fdh0af2%vVsbR43_OL+QuZzw~b)i+6Le%-r7IXq2t`ggrvvFM?|lkt?Cn1$oh_gY@=to6(TfVC^O#$g@tOywrye<*!AfnqCqmCSTW4d-o#r#rLhdI26F>tu|!PXm)b7BhN&L~ENhv5V7RmbsOT@-;5GjiYGN)L<nZizs^0CMmQ(T^SKX{*3K+&q~GcH2q+~>RfZS0tbrwOO}3Q=o=%a$Gq1s93>+pCD2r6+GtAPJG}ZdVLHe;4pd4-vdlZCWK;6$!U#$O{>n9Nj0#Ygb0}oAau>AX<M2R<PhLIFdQ=I%m%-bc0AJZ8(7gZ|z78^OC?sC+`Rn6i#9ee0z@0WR>MQIdha$(9#{t7D^8I1I*JB)rbcnhX-c9BY*@q2TamTyzI37YFiGWpM+RO!sfUl&yV4x6ilvT$Caq_hf1OoRHvXv|o$5#0D-q2QHfy{m}GN(wLmo}+4Sy+gn+gEBC*||<GzPF}}Pz9|mR_ew&tj=>n%4G<?(s@^&+ITHfag#dEojsX^DRmzozZaZ`q;N?!Sc$gU{QJ5#5?)vUN{m&SeEp&17_TrSJ4nr|YH7%RwXg)*F&i+6{M@Ow+pybkC2!N*GEFFGpnef-Sk(_^Zv^VV_cl?7nLj^^dHbwb)ym?A9^+Q;TpUSwGNPw;nH<L+duMliR+A-NyzqKr9|et8=KV7q?1Sd}pLE18?j9P^v?$M4h_@&8RSW_Y!mN}#0Q&Gkr98D@&*Q1JBvF-ZRK4u6k_OTa)S+YH2OgYhbJCRFRDe(9j_zrvW4>XNewJ8kG;6tTzWoQMZljq')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Odd_Pair(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
