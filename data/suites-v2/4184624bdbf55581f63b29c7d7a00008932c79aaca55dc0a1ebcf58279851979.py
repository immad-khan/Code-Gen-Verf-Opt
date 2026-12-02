
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_in_range as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G!y-piJ5MJ8??8H76%guF369;rfWQh(LDyKt4;sNXgqMQ_dbOj<3h>ngDI{S_{p`f7S0Vq=6Q-Eieot@d;bMyH$w>$IAH$Uf>R0y%&c&X2SN(D;*%{h$T%~=C1D*$b3UIt4C;43kgwK=4+KZl+3%Nm*wz+7C{#9wf?b+WWkw|7MFP8K0Z8o12>og9LbJRCutOxGa7kKBo%1792yv&46gEfV1u@`))Q$$+!(8Q`Zq_R6CLW7d=r(5xt9t`Fj4zs_A*sdFwwZvm^=%{a3_Q`6y#1>u$R@`>Jo;|jP+a4=nUD=-=b0s=5|`7>OQcCdUZ4=dX1InyOZ9{*`4#2B5L%L!6nuer&nYTeutCj;ZDeDsp?YO7ln#TEZ3P0bK<c<xi>wXce@jP_Z-r86i;Zh&i~h;7s99b*~;D)hk4?TIr!RT*fFyph{?=&hnQpLR*W1c5b?WR-OSDu4IpWpUM{dgehHG{3G_ngNe<>aCdfp7`Kqf`F%oI4YZ7-ZK;7+vg^otORHGi&uqW5i7WuPFl{LKtWaSb-gtiv%L96(Uhf^V8rh5b*#H@<}CvmCMyLMWs=ps@)i|SorI^lhiS4oRptoHN8gD#!BVj;GsJh^Oa#nPa5ZR4)gm7vuw@v9J1Pn%l`wtsz-O^)a1xvZCSHV^vTvqs#j#tv3}f-8>3Z|s4xZNiha<dm#zwenT=^fC^0#^7r_t5kxI-7HQa18jNmGYZwA^ivZ8`lz+cKS+4p&cH)2c~YTd;NXf0sMbI#XO-Tb+h=0=Ze>rvXaE=MAC7sf7')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_in_range(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
