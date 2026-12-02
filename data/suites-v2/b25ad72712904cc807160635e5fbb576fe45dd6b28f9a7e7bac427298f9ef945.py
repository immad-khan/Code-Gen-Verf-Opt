
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_average as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sPT}YE*6vy9vIW28VO*74wso>1zR+-LCr*1RJK9*WWNvQNO6pW!J5;0S(Bs2o63k%E}yYiy)dbbf>=uH<w8JP4+7gh$ETFsq3&;NNLZ#MXy^FRM{&htET?xG|~d73#@_(R^d^<6C=3x8abB7Z3^FM|exJ%A>_WP-DRIUM?3m4+~E*KDQay{?~8MMCZjWLEGH>GLmLI7A!%9=tK#wU96z(a{ckxQn0)=rp&@GMxcIM?M<y;eVpzK1yM-h~Rq;gMjs6_bRwwF6UMM&cmAFou65g6xPaNZT{*gvlbMs9ii$isBXuIROr9Y_d@k0S|nC163~!>Hip}DK%oo{#<OoS2e-u`S0ZGh;5!Q$6hqYT(Qg}0U_Rm%%~nBYvBS_1)ww6?XrMEg)SJe1j0znsf`&S;<glP*F-R_^rX9TLpwRRm?55B1sfq1oqhBneLz$5VpOux_t?&|qpwS|ylLcicf;LgE|Kv{}E4M0^lS{~O7q;Yt;SDGZw(Gr2VMU>^mlR&9xPk?TID_D0zyd%!!6^(&sO`Yoa!q!&{$6oyPK30!G_sIe;xR6z5=&^W4E56q_QKpjz{3PBxSPTSSjS+7wrAMcV3rkwagai;p0|hE{@+j-F&A2x!Z*cPC`E%yP3f$`9<f0i6<OEvA|>d-NwAeWkjmk}4)Lk<&AO;~w>aQ6m>jKfXEBps6>aJwMFLwN(IT;Mpe3jV)B=`~y>Sc(_T&bF)jK%!0G1P+M`JEP7eP}jgDwHmt0c$3kOY`XnKL*LhcK@a%&Y6dM>elcaT(_*{~7ljf@i-TcXli_uZG=Olj8kQ)4Wc>-YS3F<vNmop1>jG1E;C6UC4|_WBVv`8I2VJ?jd*?FdxuF(5U8X5Hj`THXk*OFqB9zQTpG{lpDh|+brx+9ukL{MwLCVWk%%+g3Wx#L1D+01SdEQ2{4Z4Q~+Dafcq)a%Da`Ufb|4_@bSBZ6X_;sj^nTbtM{PWj?P-v?E|sf^OV2BkB;O;z8Cp#irQHIuy|EhaaG5zH>R+wx}dnKRa9h=4@QDX`7FT`yuFYc4yxf`qvt+z@KEgF0OfaMb~cDN609}w@t{4~O7Jaz!zAGi^ATK&=bMHtxrt!XP7bR9Jp?=WN`gYSg#@4C-7E&YL~z>3-3qc<1nY1kgfnu6;3RkJg4;m!a%*t(gnw9L>0D+5CSv@>7{4Pm#NM8OcmR%vLtavdyL6Im=+RclKZ_VF&H')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_average(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
