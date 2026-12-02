
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_run_uppercase as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}41O>fgc5KUq`u@k4HX(-}bTtFahTsSfyC#^~;YOElRBh&)|6v?Gh+n-8*f&T@G<K3Ov8Aojni83?$=DnG>PHuj-TCLZ?O?&lmy*E2MKAKOL#VkAhb$&Sin9cu|(JC{w6<>?&)8Wa*`SHo(>`(S3pMTHGF0B~Omdn}aZ2J2m&$H7qB)NZWDBJ8imMwa=gIJ_I07XIr0r(|dL<GOAw+TYoq0w+1_3%U_MA0Hbc`yVK8dOa;jf*h{SjRbNMNts%Rsi1d7**8XrWVS;$5jRbr~r2Wd0ARZsBnvCG&R}qMe_lYP>iakdkFTF#7(g2lu@l^6Vxdrm-+RN#ka-cs^G4)^>T0hdTpY~h*FR<O|fy|u?`rlLcDO~sq}Edbz6=R>th@uRmiP2G6MA`PwJUz3%=r|gPN_pBV#iRoA<OoCMF;a6e)Bj$`ES~N@mBbLsJ<k{_m+w?{l7@p>;uhCam`>v;aU8<6Sg&LnqyLli=fCJ-58bOU4?kZ7I0GcU!YXoZv$NVI0rv-gw(>?C&4kvv<g_@Hsw3r1`D$dXDvrT-xS`$b@-TEg6t3pZ6n2%UM-}ctr<u>&@)43YmY`pcKid?IRa8w+^j<hB*R~cQ<%hz0Y^A-<YIfJbg#f|0x8GG?65)Kivgy{}%0wPu|VXicl=N{g$NesQ)nAK_eR^<HWYrZLGRWRHxv`c@5%A{nxOzi+aQ~mVdJZ{||RFA<(1(_nx}WLOEmI^6HGmw!DG|jx`d3>gH^gL%d+b3=``vQ6GVn8&&;<BWmLQza+CTjvEMsiREBD;VX*`XO4B?G*NY1=Dt<>f5w{xRR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_run_uppercase(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
