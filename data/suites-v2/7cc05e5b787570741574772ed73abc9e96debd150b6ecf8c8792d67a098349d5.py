
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import radian_degree as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sPe@xGL9LK-ONXzgwH@c{njqY@Jxv?U?o#l%P^_7aS8LfSHF6La>M26`yznV4f$Ru3i5Nh0^AJSJdSJyHp)HgrM=Q8yz{Z3!s=f0o5&)3HHkI#2|?D>7ZpU?NN&-dw%8jZ%+`KgobOIc}qB#ie9iR$z2(dh?i5NQ0*egTG(R?@AcnqUXjfNIpwAT^$|TCIb=MGhKHI-=M?+Xig3+WY&|lqXu!v(O$$ewet`C>+j!I+aGJcU%!P4AfBlYs1a?^wocoDk>o`%Wzs>pW*0a`~$x{^Wv|-9kt!`Ye%9Pm4^eeOd`>H(4#5uEVl~;?Evld4Zl#ABWMnMlibWXo4ZBMP<9gib3wm3=I`lrL}XYDT9;-m4;pZxb_w$ex)jtnC+T8Qp`e{ew)*k;_0|j~Q>@Uc^T5#}m_ayP0Zj{O3LPKQN$q*in~QUY?g<llFN5|U+!UXAQfTu)L!3STA2w8I7lE2QwEZ&=h<V5d)%LFb?)WI-u#hV*v=(&RxaHBkxMtA}k5ATEi2+sfa^<hWH|uiExJmarINAcxpoHUJT(1$MMS`}sz0H`nQOr&^GWbl7e;k}BR{j;VlaGu(@wdL7zCF<HtuH;ic9qcff-3vHLU)A<+67v?XZR$qouZo;yEU*yD_8Sh$7sp`X*M&o!gr)8*=_a*;rjvFN6p*Xm4EW6HE@mDSm~#4KD90I&70u9%ze~Yws;9`N}aoN>~u4e#iE6}*V&@Q>PS{i-({ewx$BbeO%WOTxF-v#eTNJSHr)EH$4g}B0}Y$C!#O8FH1<S>r7pogg-3{)yar$2_^`fHJH>vu3tD@-&`{}OA$<XAzX{pRcmcHPMrLLDtu8i>#%SsZ;Al}i7oyt=Xw}<@T0QR)u_u><x~{2Rwa`4A^fhRNvDx1=wT{WUxo#z-(acK+WjQjaEqI2$W{WpW_6!c@))PtJe))>NF`$`aBj-IhCX!h=XH^dE<{_Vb|7bz&zBL@}IvlRKmzsS7#R^>l-Sng<Rof_Tjf<dhiEagMzjTRR!n`%4U8H5CjiB3g<)&)a=i(gmbQf`rCnB%9*V*DLP<w_Zws;PQ&bWO)%-H{uzJG!?`t1Jwke|rg#?dNCW7$p2Zvm*TDxmzF<vo*);7pb=!+dD3=1=zb_iz>O3!bcUI(WcAz0c@y8rrwf#yc&#UM5=s>Rn-)vLsUMC><Qi3>9e=M=f+Hh1Pxw#mOoGRkftqplh?+{@ako(Uds&s{at^Tg<&q2W2kLJToX`K-GJPbeiqaWWS?qd;KFT8OaC')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_radian_degree(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
