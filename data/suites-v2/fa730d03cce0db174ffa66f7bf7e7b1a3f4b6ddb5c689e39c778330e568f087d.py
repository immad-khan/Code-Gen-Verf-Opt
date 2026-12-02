
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import first_non_repeating_character as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~YP!N9<v$$Xm;NL8^VCM5%rpBqeo8OXcEm<Z>yCMJPJlHnrki4cI$!<&c<5aObV*Z@MF50?ZRx_}l|lL#2kfhoj~Q!x*AVNNV!0=TV|A<ktgq<KV}808qcBnT_fA;DlIZ4snsBhLy8%8f9gOuH(H>MhB!4$TY)vdzFS%9cvzaJajcr@NPzd)#7lg$v3Osac<FYsCqw;DkD?+@nYi$cKyjkZ3274idsADU4UEA2nTsY_LCd4aO`DVKJW$mta9vCq~F15&Y6}z(~Yu0=Afqq=FX-xz~-_2F6pzKq71kpq<gJ)Ha$dfN)P5y)Cq&h9T~_5<AfVTdt^~%t*=r!gC7;(iubngj;pV)E7o;hbduK04atc>>^F%$PcHDi;$eOfJQb@4IrEvL`%c7sc$$Dwx&{CWDo|R3f>)VBdu*i_FXur2}cz(-Qf((0y2;)HXs9p4-`pIyNK%UpgKS}_S`@_g}MN#+mK!s;20EMmL7VGF#s+aN@H6e(jgxYBmm|)2jn~_iBlyaOw@=o8ns96j#Ulr3KF||(gDI1=c#1kU;zl9bqusqU;yEyy94bMngWDBuMf0SXao>GjHQ!3KWS>uU<R1u@sMH>r9e!~0g?mi%n=3<v0^~J)=pZuj4Xg~)2)Ga3he;GlRX3N6l8#KRxM13Mja^pYEipaVvuoos2rro!RUiEQpJ&!07T$54YX5`9aB9RTycxBq$m+Ny50?-s|EldqC<)pMO@efb7=2OY}T%)r?pf7aF-{Z8*PY?00{Sc2OgmIyyIwV86pc9QKC73@){K1*duhI2hOn{%m#W@cOtIXrVqe9mU4RlT}5kvND<2h+9|{VL_zAtG+L030%`z1HvoyqWGw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_first_non_repeating_character(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
