
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import noprofit_noloss as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@rJ5Iw;5VQ!01As)0;~*jB<J=&k2qlT|0Vt3nr=Xxo%n2xIiQ}Asn~*+SAW}qaImN?oz_P~^nvJsBoi{r>&u=qz9Ot^RIm&;+uai7{96Qc%_?Ox~=Ha=KhoDG>>(e~Eo>i(sKQ$(t?~Ex^UY4gu`)X=w@{|oFmhB0fS+&akt6`zahJdSVC{sO4!iHK^L|CZelwUN~Qd|`m?8{Uu6ZW9$WrF3WLX{hV#qiL}PX(TNHMJ2{EroAoqCJm|6Ipv#XT)l|)M)?JP6RyjvUWfSxUrK8JdZuw2`@CV(7jX|q5Z<hKr{7fQ?a<Qt4o7kJhrRiz&SDb-cw_OD(i)@XXN|Dh+cr_n+Bm>;<eI7kYEE~Y-W!W+mwp*)<TKI$ca2q@{gmL>e#X$lT9$tTz!AQ<V*tMFx9Ty?aBK4_Tu4fG?*;gPoL-aH-p+fS)_$Zi7J<_7ZiC{MOI{lNSzJJuHLw~iZu*s+aB))gN5!CH;r95tT`}N`B>yc*NQ4n8GD&nmp#8Ua^jtC8m4^Ni34fAptg~|e!(v@5f(THpd-C>i9THX6}htTS2XfUZ^c}g|H7*Z<z}|7eTAp=3S+)Lt<x=E&L3BTmc{')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_noprofit_noloss(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
