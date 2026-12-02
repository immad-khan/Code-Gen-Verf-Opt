
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_Pairs as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~djNo!O=5N;=NCYj93#B64n7*P)f6j59djN2iIASwugf+r7N1bKf#5Co5cKP|tY|Ana<UiGWqUT-g#O3!q6ZCzdURZmWT2qBIZP6uayJ};aRc>xG~tbs`Qt_E__tXgd5G$LU_iuTfrv;f)Q&LOPAiDej#+v~@U_4B2;a|C1w2z*zM8zOJF8BKhQYMiZrtOA)5j};&|y8)w@cHI<T#au~HVn{)G(_n;OZvwdjAGcw256BZBCqUi-`2^%ES-RF{G~~+IMw7-q+O(47nK@YpWgZ&baBc_4ZevTm2V@_}49EcxwDgb&aI3GixvggC#)*U_@_n26W-;a+1Uw;swneX%6J5~`I_YRJvpg}E(yUoekrjGq70Ggn2{^PrBH_NPt3IOWJF+v1@)wNcjYy4_iMf)1+qQ)}2ZV;=LgQcgAkw~>i{+Z3R$?*%rR7#BBk>S#70~U#Zs~~YW*a%ucfk~iE_>BxzEO<1n^3Hh)Tu>kl_B~V?0PNSXdpTi=H#)+4|*KkH3BP<k;$#JFR_g78;0+kkKr~g)uFH(6<U;RwQpiE+*gzmD+8rvVpOHM0888kZNt%~T|p<`RmU00>s{fL7)iJdu4etz9tBapRI{u#(F_lW%K?qp^$tzYRdWEj2Jyn35h1oP!Di-#-BD3c!t^+=ixTTydR<I}mVQ)8O7mO1LX6TtUVTU8*JbT0)76wSPZY%0FO}gOMJy@`Fi%`<GwP-D7&PuCF-u&G^HwIcz9ZTcR=;eZBD$OA{cjW&*yk(>>gOU02RJVn;67i*Cr$qH(gRSQr_X1evkzsi)$9*#mhsOM8a$2ZbnA%6vX5Sq9B`~O4#gvQF8V1ILsM4$O<2)@KjoNcpy11o($c&?+Ua6<8qhSGIfFodNLldJLx1wI*?i2+W#MFVV@^0JH@@jTrW`4+U_Ledwe4j-<Px&q&J_InYsAvPqKT%?jKau)>U%ksf&Ez4Gmga%XDVXKU}%4hD@Mt85t8U}(?PeH=9RI%vMIg+0O-D5K|c=IAypL)Q1TfLNNi!Xdp4!Tj^yi<ut&^0ed%Z9Y}@hUNs1d)7ALG-xU)vrJ`#ObL^A_sBT5wgMd+cf6<JHGE8oJX^S7?j2niNT*6!rEK;0<TfNhmKyj}0?xQQG2FGYTKNvr6X8B%sOpjz2bXz-VP`=W)1wtdp@jcMp?`9Xy<%QlzK^(^_R*1y}DEL${*O?jaZ-Fy|OEIa)*C#(TY{4qsEQUIJVpGce!m+CFMGrIh!U;WpC`iL(=hoT?MR&h_4g-}lasv5@poAaxMsd?i6Bm~6Blr!iw#3@yKW>VRXRkHxtyjS!bv^ckgxZ}QOgJ2}=9kmR`RG?kKng1Ur{Vf')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_Pairs(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
