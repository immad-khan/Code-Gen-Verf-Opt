
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import difference as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${U`Sx8h-7zgm#T*qb9TrzXd+{!7-Ek_G#w8=DUN;8)-weDow1uZIikfMwdAEcyukQ_u3LZYN12z;<i%R!<9Au}j4q9lB1xA|Yl|B)W%8|KG%zVDnf=bk%mQ>j!5+Htk>Yf6g{?hNLC;({<LiUz?|6z4}J>qYT&2I;C^kQ#{1_pEwOY9Tisw^8;&TAnpf)c;kkLr&W_J9FG2pLEQTA+m=sO2(XJtyo8gP$r0VULW)PuJ|GK8w5dl>7kp@13M+p+m}S-+&t(-af8fggq$RZzulX%4`R39<qA_FK_j8;rF6Heg*wHM3{y8{E96#JFJ&bpd@zKv3KBgNMyZDM&DOEI7o;&*=(PgkJ{d&W18MCn<)|gfj-7L3P6DL9Ku-yRczqWtheF;?s3}_@?NJ?+cu0A!CnXuuHSI(3hWv>TDhEO?j0mzEa@^rZSpboHgq+<FN1ui3GD5lo1DUf7a>#0+q(H`M11PH@Co&@_amq=kaHkYOJ`}f8f+45kh22;Pv0f8oKP3D40B0BgF<%r`5dx{H6h>7+jOiwh+6A!`=_!Sf{NYxP@=?~FC{&Jxc=o$eDj`RrjjXd2a%O`Eb8;b(zf6=0$d1OCxlzi)Dmg4#=Hx&+lCmg^m6JKCp=^e{ZfT~(KtAg^LmAhbq;bqLr(AhbjKQ397^JXCsJspGzUn?@C*)4=3?&ny>q(&aLt2gsJ0?MfkBzaHNvV83jX4I$y*y!*FXTzOAX$*F_GHQ;<+e!{=A5teDv>A|kQcAwDBB^n!68bNayEu^lmf`hD@~M*kg&YNlueN8cPA-pAU_6DDA|zH{;3o{<w+?M)@6l^+WIN!$}N!?ONoFO9tmf|0(sETK#7D*=LoAPg{=QFMM+a`l8z`!3FLb71O;zL>1pRj{$Fb$Z+@<0&H>16>u=`NLtHNzG;<P-aJj}sW&R7B#ih>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_difference(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
