
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_Abs_Diff as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}43y>1jS5Z=4J^X-yLK<Lu&26TypM2AuZ3WSIh0TLn#G)D@Wt<vQUC}?;98VX8!B8WghLq(GYL>fy_(eQtq*Yb?#$KIrIZoT7~@i#Ny%;xYxQ55IP!`}SQ?ZJGpeYdzrJ9JCw7WZO3NVVJbd}-XT#>qEMplL;`ShS>4W%vaGPP%c6{X3h@+IO~a%WwDCDqNT^J3r@-_H2Bz2MQPC?EzS1i<DY&%h;Lt=d{n9MZ+(OK6^C=ZYxEXgPrKmL>C3yUVZ|{3DO3(O+vLLs(bKmvCHCEx7ZJ0do>k**YtH0=-)8mX(MuI=a;jixpYpLE%j)lv5MMmEuQA7*xoF4y&*(ai%T7gj$nI|x@}*NJIkgq*p&J!5a>hv%5W`zi8Ec0qW=U^lS;v{9<3^sKmc?5s5k|dyk`@7TzZDcLXLGKi-*eaPCZF1K|VB?^ObO2$t`;-D70g)FbXY%n+hO`lOUB~C2xCC1Y@YES%$?3i#Z+~DR-=3Zw2(P>i0-^h+30mAP)@+QlHo~R`}(o_wQ{!dj0a^{`BbW?!nV{H}<Ei53hdS*xT5j9z59_e0V&6_3Yb==KY&1YtuX1UoTyLe0MFI%$WR$=~5T+>|_E0jhJwcP!!8Jlt-M2JoY-1NxK%<A5eV=EYSsxxPx-qM^fTgeaZVu*A)hexJ&XvmDP`X64Vi~#Ayh_N6ZZZ1|B%<J|r1Uk!xa7>nJOqaHT#;y2_lbj%U-05W_gqFhZ4FnonGrY)EvuS;SB`nFF#7XyHJ1l*npbkcCe$l$U3{QjmB=VHqCtQcxSwTq62<!~iVyiHCIvK?DO%G)ly6j(<9f81osi>ns99g^`vC@ulM|*rsvN1}S2v?a~eq`v-7cB6j@XQWt4zGt`oy=Gw25Q7q58znqX;OtwH5OKCC#vMwvjgEh>=6oUn+^<s?fQ0T{Q$I@Nqd{4hJn|KjJ`Tev2z|`>T7$K`g$XL6Q<>YK1Yl8Ux>DH^~N7vV=YSu#~VVz)ZWwA+yMaD*Jhiq;`Z^`gBO!){)itiFLCbs`A2rbL&GPsvjEk{DcP9lJ99V&?r5X%7z$_XdxrHLUB3f<epD3Mz(6q(-Z^OH4Tbbh<wybj@xY$ivbn<6h6jTvyJ6z1@XNL5g>^os8A=H@!(Z3nZxR)k_k$3KRDvFv;aMCE;OFxy={zR9so&LQjrD$${9a7F8N_|XF|?1h5YUcSmH-L3xzf!q)0')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_Abs_Diff(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
