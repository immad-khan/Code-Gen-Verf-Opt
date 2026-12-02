
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import all_unique as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJF^CgE6y5CZxw#}Fm_|WFl!NoIvGBT+R4F8+&=d!elVpqaEG!mmf>v4xTH6T9fvudCf(WMb4#7r2NlFU|hoEPnUChk7^Ydr_pPfCgnA@GqpFjWq_uv1s;~S3Sob|?~*}twg8z$mu;)+4McADvr{%nZFeC(m8rdqLpR|tWL92U?<#IiU@=U_KAH7fNYNB;SZQK>KI<|aZAagd%;x&cfbQmU)-o5VHrb{L(bY>*)Y3F#3p?-~>b2E|xLy;+_*t5wc7^ZXQD{`9tfvF$auBQG*q>#2&Os`I^MGL-R>rcvSqV;v4bKvX{E+iWtI2pDL?Nd-qy(nfzkcHz)5%U!jc$-Z2-Y8w*q!|Mlb7<TNuhlB@iFXS@JxI<Av4y+tbDTugPP2NE@Nf*^kRuU+yGf~DkUqth9nXn{KKbUYi3+g{&PAS5Y8BAFsmr{@fk3%U6vPU#I4i0ScTcsF8m^5LNlcv)S#*JSzGJtFF6FAFboFz<+ey-iUx^i=U7`3|V)o({vhhW-|_EYEj$+cm0<oJoo?N)0T-S2cCFP&a)M9<>Y_ir|uU`F(!zUM#ud|{|8v?G>eAX3%C$0x#UX)g<6d6;|eZk>N{#i3YEYb$&w(;Ag=Ov+45u+<#$F@Knn$5dT3BEhZ~Je<#uOtuc(e&3im8q$$xHHUJ|#`dYND_eJ5w#5-5o4=;hsn+Bb@D>c%;TTP94@@8`w;Ijq<mk;*=(Uh?1O@7>YN!f<00l#h8XQ$Q(|Rkrng;Mls|Qy&z(O{=jVUfsvY$l>hdN|)E`<}8YA6cQp@~tXj+z`UOUBl9S#1aMH7D0;@QUjQ#gK+Pk}QHFR;4{#uxM(0Vk{dNX+-bE2`1p{ha60WlO)A#j>WK_J`vjsMx-3|dSm;{wXJ}~lZL}=OW>ym?bwAk!INcp0S^jF+C|-T3(MzRE#^;lM&Fmal|od;!A6w_rq{CVZHe^B>xGUz|M;c7OZGx)MlCk<LMpi|*`D#TBy79S5yE11qJz*MN1Gphzx?y)6@Sk(MORj(V!_3qpeXh%*7qk#L$omY_x~ELC;{AmaULJ;&@$XbzsE4%R&5VUgG$jXmc0Xga)Q><>(flSvvg_i+-`+$nyYE7h_X?n6SKQ;Yx7oc&&^cLDXLGmM>BMg%vDxooAfaYhm`Ql6vSmlrYZRgAwTea')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_all_unique(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
