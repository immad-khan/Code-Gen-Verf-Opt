
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_octagonal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U_Nla5w6vpwEQd&S}$}EEnf@2*)#KcBLj1$p<h=_oQR79{bMq^CSq|q1?jWN-s?p(5TsXLc0P1wjzb}n7o?@Q2sbaR^gdf$EL+;i?*nGFO2U7?j=_Gc}ukjRGqbt%Y(R80_4BFW@HrX{m?AXg=^G-OKhWdSlFIXnlsCi#39GAVg951ElP--lF5mcoA}xfWyv)%ri22f6MF9zb*ksh<xaF-Z`+u3hmyDM(5(xdf?{Jk5nf6f(>wUttxJ4*z$?QH5nbm8XRzd@4sF#5K7Jos=8e`P*YijpQXyqr$yn&V`a8<})t&Is>Vdv_v3ECEdce*J;g1uDL9EKMmO+dCPa*bk0v8W0HGQkS&stN=TP`Q32WNDq@g1O9tXIjPq1$*TbJRMS5zL85T?8ya64OccqZcp0P5>KF@M9q}}sg0@*7WXo8eWK7=6qC7)U#mt5Bbq}#LF3fbc>H$rwxel(zVKebqnHKUTAamYpYeGJkg8Ek`;NfONYlqdWMWZwOH2D#-s_#Cp}GkgK5ccoECspLC*vCXqlg}Nevf4^7<JcsR&5lQJN<h1*K6w)jC)d4x_d=iibuVIF_-R0MiMM?83$OZRn1ai<jcS6ocmir<7uDu6x+?Do1j=2}zkYPz+7&72_?t^T1cd8*fy>l&Oho_|mvdfj$LpJ)H^C5lyCUimCJcq@QMo&}$WJnTBLgK!0b&wP8*C9w!5<Le=OJ?6dntbwwkXGLm=CjGSvIuh4r!fFIuMiu|%5VFTX(9')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_octagonal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
