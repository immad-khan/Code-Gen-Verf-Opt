
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import set_left_most_unset_bit as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UG$8Hos5QcYly#^Z-goFqt!v$F)Bax8^Yq+lfV{9Z7TS$Z^ne1KLJO(FTfjcIgY#fh%0BF(`9AW;EcKD|I@~`%rs_Lrhe|9JD<Z`)fg~=%XaE+2Bv6O10DHdBGSt_!C<hkS}$zR1Zftasx4fCe}^0^YlG7$aGlGtUeql4{olA?sC+Z8oQV;UrjNpgy5CRr#_1Syx(XU`-r*u5GtQ|x|7-4CIAn-4a1QDh@Y-k+ybN}tX9JF|^7Nn?5>??~!{>7V*pW>~!rbJKN-*~P3UBAb}?O*2np=Hzj<@^{6|AjVZB1FT$?yl2)AWz90{gyb@_=KO8AlaebWrzBTNN|I|lYech;V0JSqGRkc{)>#d#vncTR29fiu{8LlRaf<HXzS~9ikj#p-kn~DEkn~ADk{p+G(Hq6UZI6Q6`JxVgv%|HL^^6(QHpaM(nPBs6BIV5c6szfpK-LBO8CT_Tz9F~$7^h{qog@$ZyD*W?s_?9bzE_>TxQw5-OOBFUP}Y8u9g<@t)4}bW6S+y!8JylP`9yNxcY;k~4lt%U*v4+jL6VNZnOh_oM{QQjYi=yBja9j^R>^f{otE5S)-Snbo^Cm-%2j6F3;euQvX><JJ?`f0Z-ft#B>xzhyRgCSoRJuISkPR(n9B^xV}pFVCqyRb=S%*3;qLl=wr_<GGiFWAuqoLmIl_MG)K4G#DT?%S^Q--BxG9lVo}R>Her;BX+~QgFs{D$TWgXkjtd*&w{sFZCgzx')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_set_left_most_unset_bit(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
