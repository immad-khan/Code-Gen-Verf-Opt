
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_smaller as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RT~gFQ5Dski$Hf%{7Z3`C(n5vZDug?50&k!v$h!yf3S2;s0L7EOrAi<50e{oo$xL@o&m=4G&}6^v%=Gks=K6h>Wv_bI%lNNcs{WPmT=ozs;9rpg0Ob7Ki57hTkqig`0Yr;oMc#PPas{OB1DOyo1}P*fLNv!$3y>;TfjlA<w;2Ih1M*m?(kK0fZcTi1gIK8l$SwK+$hz2bP-eh}XMb9Mj*9=c`YU!KLT;fCS+OV2t;B1a(Gf?=nmdh(#To&-py@pzQz=@$1Mm}&*%AV8;rSzw<0Yv8F7l^Rzx-X1O7s^z{{(VV5pH<5cliX!OG43}n*clo@<OPRmp@>ouRy*4xr9yf@;f|#1M(TjRYlHIR>>W(EZ6r+6(>MmGZd66PJx^$Q$7Rmxwj7kz&<)~im3=3TsR0EVr{FPz`Vr~kYfU7@H}sT<e?>?6UzrlB5HC{{UMP3MpGM2uJ4|UX{YrifTl|x)wve8PO36$qykl>D9M|snN=9>jmJ>+154|}4h}NouPrM3%9NNnhy^SPMddV1EjsA*znq4t7<Jl!3=^wy6+gy8Jpwz<JK51Y@62?mLzB_v<nf4JbePteUhg7g2W*QQ`c!+NEYj-Un0;n!xhH>J)t{}bu0IJ@qH=CTQU21AQ^{qkjV7#ob_Z5=f=$}SVyL#o^mb+nQh6Mr{3SP|P*+%sqCCN3+ECah__}=C3FZL16CS5Kp{~)%qOFQ>suZd6JTy_A;e8iIBMV3*$t>=D$1>YL&M2b&kLBw|`(LD_PnxIX$R`1|6Pu{Mh_R|-86z0}3@pk$CIRlTk+U_g$vApr3o_k+rS2wL>Z~f*(GZ(bls0jp769!Pa2%psmAMGz#QHkw6KP=Be>E2T=;=<YF0&@MY}ZCKHrg_nZey&#*3(Y5*l|{E3FVwdti>wsz?{=_cbuSj##0tMuP<$Or1}=6ha2-Njevv2cCuJ^(k^sD%Uo{kZKQd(?=G^C*%n)RsjnaW3lhgt@3e6g<vYnu!Wha!_4<^A&Z{gP<1D_XOxdO|8YuT-tV7_>hJO;_^WCK{@X1Dbw2q}OG!T>>T&b;?1z#cx;9C2#u-iP@s2xVT%(+HH@}nLJ=LL1tjO}ty#Wt;f5w2hBtg=5>0R9YiI?)Nya(gk+PMbtThpdQ4FR!`?bsPf^Gnr5L$#p5rOnVZG3cY0U#5XR9#D$VE$kdbLx?9-31kh)itJp})tBDe}o!KQ!H}gbyZ~2N2zrrts5LXmbD)&uAeO=UL)40;IQTvN`n6};mV<7r97z4Mu+A-*$r)sBkbFHtgubR+J-pd9`ZAFx-$0IkX1VE?mj+Zq9ytp*^`_`WJyn11Y2IJf`RIkUfwifl(6o`3kOl>Zxrbe|MkfqV)Mv-Xv21})O{gJ0k)JwB&d+BA)g(x#?*v5s$KN<fzhX')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_smaller(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
