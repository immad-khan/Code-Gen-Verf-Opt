
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_max_triples as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${6-Nl4UT7{~D$b;f;5O*73sHOtC!nanjCGb^1+D{ZmGWvYwQp@KjQi72Cpx<!}hP=rB{(4lOxw1tQcm3Xm;$O!b%p+jK)UeNj4<(Zk!|9PJG|9{`-KcmMj7E8A8sCD{d+@_#!&Ka>Q_)&rs(kX|ggS+#+S3JJDJbT?|&M#dXx1io*pDmfm@s|WpLKN0g!WGU?qIDk?R>%U$m=9!;<d+{L(Ns|)6z;KelydUed7i=~b0QTUQesqfiB<8Ezr3F$$sHRcSRs>r<}2qX`)F%C`P@U>%tp@UEL2sGFC<RV!PS!`pSXI0B$2z3BDrnHT0Z}umpLj=AXkr7)fDepmp#jw6Q;125~{G1lBzzJ{UK?RA&6PnJs5zTm6GmQNQUHdAf(33Mjd3c<a9G6Px6O-HcEciLuw_x4UkQeh9<~jNqi7wi{w-bWQBRs7|1F~Ks;o%#E}3wAekJ1)R~EDg=kRRPg%7=a-tTpL{bz6$(D?SKn_YGh9UKmi8e@qBsvMFqj{e5?=YSvxxmg<l3k^!GJTxE$Z<(rM<MGZo)XA<Nns@<M{++LQX+}Vg*YXZPDq8>=K@Hzq^ug!CP^QKw3_+(0NE<}(FxHD;2wyA<VqSTm69h8$TG>zNQgu7C>=Xy-nft)<g76>mI*1AWM)CyB|+aH`z4mgkRnN1Dx^bF{2kIFN$!U%m4rq>+>+J_$Tms!F~~kiS0A3syeWNmky9>d&xdR`Q+E>5U{1LUQf8hs57H>P(hVt;oKJ!5ki0t!DV2QW{0vKuT(x^;$gI^1c_n$!4|yr6It+O&=^24ENzPrvTFqwWuS0fAGHyWLm{b0WK6@m!w~+HfVy!{WpyW$A<heQ1WXLng*p$sHZ_SL^{JrPpGOy;v>9zg=uVtw)')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_max_triples(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
