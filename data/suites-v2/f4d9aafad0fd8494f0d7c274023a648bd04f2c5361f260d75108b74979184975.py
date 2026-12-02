
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_char as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qI-)j>=5Y8odZ5oV;UJ!pEqP~a^BDF6Hf|Odcib|1M5pgfIhML@kC5Tyk5ky2pL_`n~5quE@5&xU(f08HfcD<dM-A$S%FB9&*-I;G@XTH5`KPeOnr%T(V^heBe<97dX93@^q@!ImSojzX4@p7}pIBWJE@x*H;9usAjy<q8!e9ge`_Is^3;@JcDGc%i-98T1`#0&WxdY$h|JfZgNb%HUkXJ8G3hcAbV8%vwZt*cur?Hkd}?rpx>yYqDI*}6!)PU1!U0A4;LeWm<lm`Y|2I%4r^hRA4#5UgJN+Egu!8jWSi@<5xpF*86cj}2uh&2bEugb)ZjVPTNLDa_Kh4aF+DDg>+OQ1$$gW?pw@t}uu<R#nys{WI8IgPu^s3I+5@DAf}YLwnC+y!yXq>}BWhvLazNPoNGyj|F#qEMm%0FrwygC>09>pBNj=59_w!T__X>S>B6o4!#v9OBtX`2olhqzI<eiX_o<Y8Q^_IvaJZaAedydNO&-Y>am3BLso$qOL^1Pqos%Qw+4OZVV33^VHk!8x{fo>=Ufv}Z^DT7JT=<!9wF$k-*Q&7E}!C<G%|G0s#O*$f)0hSF&NFNMRPVLnk<9f9k-@|4tfu7@nz}^W`p0y@DZ2CmZdHarXC!K|8QzwP`<EW$PPdo&fb@16GK|_Alnwk&toQRT#C>&Tc#Gk47M?Jv@_}`;Kq#1lpC6N7eo8BR!62-bF(zSwpTD!jT*-dnfVo-(Bo7S&d74OYO#TtBMN!;t!RMZi5iq+$JjhCnDR!=2(}<G3JXJpg}@dSOdHLomTuCNjLN^jp(pDs(ESPa<C`KETbaR2(h_lul6!@r{b^od=txhR*KRd~1#isGtLpB0OH?b{8X>vo?_8n=@Oum|n1xy1<;;G--m+U6O~J>Z;y_MdZ7ePPWHq_|zM)NiQr1#NQ>DSKQ-Y~qT<6c@k(BROcKXu!;yzU<*H^MY;pC6SH}?V<$?v!h@P%5*A7QwxaRoX3ft^5WSQCnTOHuOlg^zA$`y+zfq%yak?ts1-FqM6VlKq86Kz|UcPq_}8vbR8&e`5w0QtA^;1#$VuJjdA3x4+qfe-rv`vj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_char(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
