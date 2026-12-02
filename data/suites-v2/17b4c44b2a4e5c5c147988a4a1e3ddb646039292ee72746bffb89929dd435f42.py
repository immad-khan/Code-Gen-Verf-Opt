
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import big_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SAZF-w949=Pa(hi=UAP3k*dWl_N`O9^C0)95jfM#1eWF92T`mkAlxF$%lq*r=nUVrR%yKno~FY~|e`+4bM*FV4#9uM>KvI@XM|2hA4@UDZ$?zrw=VlyPrSFoI70Z_RNvzh)kEPugZ4Zpq5yUVY6LD6~@?HVxi2X-x(M)~d;c1-EOlq}OHE(K;Z)8Q@GtPIV_pP#Wj#+%yTVEV3`t`+$vr<5F$IMoWL9$lvrBxIsB^$_`p$K83hnYT|{)eF;<WC(U#iOPt;mF__q^&g;|ucd66DpCMecP_7>qpX9d116^~8z)Mu1hi&RDoE?KGR?{hXW31;lUmFy!957L-II*$Me?5L0i_y5Gf0gkt}msTbeKUf<T@R46JDQrl!iaGTX|@s5U&C8Dl6Bah(|V5(h1*T7Hv%i-)06<s!Id+Y}Ms0ce)#PVgFIPX9vur9Fo-gn1ZS@n*>$sBCk{$%L~zPkps9~-h`VYQn$zQ1p`E4?hfaOl{^~a2~o1L$Fs@xHwSyp@-FsPZ&J->+dgWCY%kXcN4A%#z@BAHmuoqTQA$KoBan?@VbLg&1Ij;On$K%PS-EK0+4;Gp@k5fzmOE<1%gck4kcpSZKhl1l{g%Ka`#oa#|3%#jXV5qe$8k}tS(mi5#@50SlUE}};|`Y+)2I{EUU67-=Az7-fTp<XW`b&VrfIicnZQjmtw!XSjjxIge<~X^M`7?!h_oGzsbJzXtaFhoX?|P%x=dc9spy(S^SS7wL%p?5!bb|M@XoJ*^rRR{*m{z1NqnOALU`57=%6FZ%PfEGsW33&jgirgJSl20D(EaAoZzA&FbQr*@uV}YA$U|gLvNMq<|cpcA{!MyE&)7b?<#Uocs*Snvmd9Ly77gbusI<%;h>lVgYk^I(KVKPA-5(+-PgC=+9v9BKB~zE6}B~xO3!TB!fjv+C5D1j0k14>-BRE>p4|ut%H&nVZgF;4`cPc|0D=r^u>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_big_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
