
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@s%aMaH3?(5z@G`Si>>-zw;R<xy4)#d9semrlwk&_7XC@N{%a)#=^aP*3X_{X1=N4|ibNC}q*FD_5ET#v4P3>CRNOaBZV%%{)+LiPWu733yA3~V$^B1rXTb9<cWKYV~%C5q7-OM`Jzm@&|{Duaia|K|>N22Y#8^b6%bhU_~UlyWbj2_j_L@|fwVGhCY&l(;CBFV+1AH&!<nPS4UP-4<yV5E-h4KQVz`Ou(&NQ3&ya6OZAZ3sZhrK{K@7umw{n99A-65Ij)DG@`cXfVyK9_o=vLMc*EX6JA%yp4dHoN^CvJ)MD&d(A-ben7;QJI9D%5d+W$r_+abT@=f9hKBvcgjBcfRh_sIk#djH)2K*J+AcL1tU6f*t)d4NtMTSF8BGtVQ_q@~vh0Of1McW6sMuxZ`DAE{Hv;JajSa&Pix3G(goP0s3m8Y^^bA`V$673Qox>n@^YH2@ls+F!V$UNI(oRK*Mj#B$P69L}onRi%;z$}AtcbKyJ=?Ln<T`51tT#lEohyf6$Rn(8u)T4pO!9s;l)LPa+XzfC8V+ALv5%>HY54PJpewBoVZ$cvrsn-XR#RfrP|ABHxqNGsRf_tct2Hz7uN<3Fcd19DHucOVlIlSH^&^W0awJ>OGA`h^0T&MRP9DcX)<2l>=8g')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
