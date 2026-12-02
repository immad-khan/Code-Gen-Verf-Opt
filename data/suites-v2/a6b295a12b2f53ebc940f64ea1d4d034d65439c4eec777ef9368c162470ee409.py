
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import cal_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U`Ur19?90%~--K{knloHWPf<zAmqtY}jmsYl{wgxdGu(gQ`yb{4iFG;Jnh@yucdK04mSs6huJyeud585iL2VtZ^klr$F)5`wXx<BFk&e^^XJ7XWdzu)=Yb1!$9cAL$%QqO4Cm+7Wut+n`tl+dz8l?AlyQ{_)SpEsSV{Iw+MQN;KS@~c?Frmp<*C(G3IOmW(rg^oW#et>)jnTF20tmP2RvUSg6pHuoy;l0rZr4H#kgdcHyT&PQL7M>2i_u8cggxAI|RJf#Xr*WpvO(uA@DVVK}c=_TwJ7;o`35x!%%2dcLy_Vwl&i806|KK#<fP4eV!j6986FF@!XC@(&2eCf3!n-^Odp(7!^~86Zo8(pO7T24qiA6oK_BGVj5GMwvWu^~yd<9h-hz|~D`OM9YBtzYwbgr6!K3}0vHF0DAeVOTns&SAnAWxukNSwgtCCd_vWb!T4c7xmixeoFf<Q>Q}m`a2DdlRZ&f}}yNL1#O4E|91=ftm8Qz=V@)O{lFWKAl@7Gq)fU6Wt==H7ywzC$GY6mq9Lp+y=P<G6plOBR+imjFeU}RotCE+FrtbKzK)o;q7#A&lk`$B9d9-xwn;{UUR>2XLVQkS@~}1DejP*J9+gzZTcwKaB65C%O;X|SE-w&lEjw^$?F|}+2+%-LfwnDF;;8!vT78nwh;$1<Bgno1T)hkm^`UgIY<irvD(B5^hIXFO=a9|1a_<<)`Etd>H}mN<}R^Q_pro8|A)t76;(^Q_6|G=7eV@2{sZM|Ai)')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_cal_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
