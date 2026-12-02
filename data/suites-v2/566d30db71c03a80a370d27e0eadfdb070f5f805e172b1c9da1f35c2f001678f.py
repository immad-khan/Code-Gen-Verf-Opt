
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import overlapping as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R&1+OK5Rcur+pmKtwj%g}mx>2L^r+CH?ekPi@o9y<cyf7od;fqUdZ>SZlqxD#ur~z{N`-bov<DHyn-s*J%EODrg9nRsC+SNvlS%gNA`96hGm}gv^P8ExwHrc+<CV3Z)?dBaYVuvsz%Z{s6F~!ny6n}U>4l~bn*LT3$AvryWYEiGFVb@$pMhxB>k-f#++3msglC(u4gzrqcM4e3v2(jcdh5<%kv2b^VCRe;U?j!HtlfiDz`HcwEFL^_>h;uE<4N{29y~eP)H8BXDQ84#a+I`w^?~9za@BkkGyu)yFkRT*-p)@KTBYw=L&h+n-Hp~*g(xhiXG${~E1E5%!l+4t6|Nt6zqveH)?CK?KF_EK*E{i?PXXO2bzh0qB?mUU_XIZ1hV*4>cO-LRSh&7twxWlRTpg;#l-w#aFpk<%xeKniLyV>j_Y6@*421!!p9B%F@Yw=E?AoX$8e<>>c)UPnj2VR;!+1zp#sn|@{OQKh{GYM*OP658hP3X?98O=HvRz3&tg|Ixyu?Q!$9;C_?t|I;_9+HuUd{iw8PnsIU`#w7Z-EHUkz?R1S8nSg7|}kx<cc;~<eE%br4wd+dySd%Ti2#WE;Y@?i$~X2GVyV=aeL3y`sDYk7D>B8VK#*>*Og_q;O>qi5Y$GfhpkUDs$5bIeQ8yvH&ra?p_jm2LC|ZJCY>;QLt+mS2vfOGjh&GTJ&{X<70W~vP3m02=-S`bOfqy@hV58_!D~#g8v7V6|6t~fK&?{?7~^#>ik%t~7RfLe=vI925%7Uzc1vFr#>|gEvln=WUH>8Or){Jnkf&A(WS4eya#=V9aC2PAzzn&hZ+P3(YjLOHIxfwK^@2*JTDW?;3e6`d&qrWx6%{2leF78VaHc82f{nLRA3{lkhg`y5DQd}VGDKkRlh%>JycIyu%l-F`&23EwQTQL$z~G5x4M+e953F2hX#Ijl=BUTe`vy07QJ@Ugbn8ZF8mGSeUj92UW8sCL<{k#a?vS8&K%*D#CqD~AxTO3j^sWFw>b_8@Eu#eYLdMV`b3{4q_GHLqHj|@qRH<Q5Xk=s)1u{yo`07sOtxVl%2w0R5t+Iz9Fc>q|;Nn<SI59dK#}~{jF7xN*5ZEoCRl1U(FDv<&B3~EOLlb{pkctPtF3`G}nIn(u+P=As%|(BP@zY5eI*xi}E0{@aov14b?g24`(d8pBSx*9%4BJ<rN-9XDp6R-{DPz4<eAWaUXD9zzDG-uox}?!7!7S6sXBmd_X(8xmGi8jOKQ8b@A<!7NtrVxV;s8VNJ~+smk0Fq!t6K=V->J$n`aS~aH?9kkvW(>Nz0o&FEniTtZ@m5buy%oajdU+cf;XqWkHD2LBuqttTP7fo0o_ZW--v-%t~;T3z>$+Fw@fj{5r}f*t|DGS68{6*4!*1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_overlapping(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
