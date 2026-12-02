
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import next_power_of_2 as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|Gz%T60X5S;by+UtO1=MWB@K#9TT2nk6*0tbkZB60JP_d{YNPWCzE$p_?=58#FbglGOB!2$9EmblLk<P=DlwRS!3nqD8;R!whrb#?8ySr<Z-+@^E?rGyUpS0zGx9Rd@1s6(HD)Z8e<IVp{Fn>pzy#5wOZk~0ulp2`U+M81u9<Gx0MHgdifbmna7#{Y6}O1p0OGyHfRr@!i7<X84o<ddGg^!}{9_1dRF%;aeEX6&AcD8~~Obtsz?`ILX9Q>T*Fpw~dcMh?eFzM=|MtMS=4;PXI-yxH$VxMasbmgpALAmya88Y!5_0L_tUI;mQO{T@?>;fRgI?c619HpMD6MU_(TD4&)$*!`YRwsIP3J_oIy0`h_)weamQeIU=Qu67fh>9Mn)&}wo9-mGJ5$J<1;uUM^KLwy(gkP-9-=mKAjg0Ch)^JVbWk#&}9j;+GG=q2qNKK7Gyrp&-}3&3guG^qfRf;#iGj_L<TtyrD>o1OQGb-D{~I#qy<&j5K0uJ);_au#;iO*bC4_gN<&T5pWMoJ*C4lxOn%s5=%-q(>uJljkYCF9&d!uESndty@TQv#3wNWEyIIra5vSm<+)#Hmpp3u=|~(`L*pR#C^YmCIR(o>;EzF_HMAAT!Y!itS-&4-f*mZ0#^SK&~4b-G0Rrifek*2z4RZ-{D0B')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_next_power_of_2(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
