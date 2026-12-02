
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_min_heap as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FaO?KKq40a)4Y_LrVg+ShG>t(az6r6xvPtf<e^2vIioWQ4`nQ<*4S(+b1Hwxg9Mn9kaocG^JlKhyyfBN|IbN)eE^QoN}GBxDMkeMOo>E(QTwlOCfbD}XP8q1#>QYmLMa<*eN3}-l-8ums1u(b^Kw-mT0gdy*LlC-g`jnSql3@LjhE|fomhXpX;g)<O59p1kkb$`1wWMznX(3ZU?+O;9ihI}?;W5||hoRDv;X#G>rxFnWfaL|&yW=Td^3#vru{W;;FAo%s?dc8JBWBxY~asZi>VM$frgz0b3oe50wR`-Q@fA)r<R=B!P^P$30)M5grhTbp4er2H#jUUB-=~rUw)r84h&`40nwqKQ)6d*Sy6K~EvdA%E$Q}(Hv9Z_-0BE(tN*H{!`?oa@<NdyX1JTv|`mk?*zZ}RClbjP^dM-J5z=GZ`=q9yZQVbvVU)oED3HJBoZ80xhEbh#67*iSpv$MwU^8N@eGr|N%W88<SLl_H5b=H#_RXo?|)Ua0Zd#pVLnaj13FC{y>=T?i7o3u|W(gwEvF|422_@XHz~o=t~m5hnf&VR}h@x=>V-Y;abSg<!*JXox)`6%CetdkQdT6J7>FO^6)BP{0sZgR<F>-#rOTs7*BeSIL<2(S4dGysnKvGs2WQ1_L{D3ZZbo=6FXnayLhW?*EvxUMb?VhKo+{m#NS_AswQN4P5GA24F$fD%$=%HC^k~0SlmWYGE12a8gt2oV_Z(>(Rk*0~SUNz#BMX9r(qN9VqZZpdjtNQTMPba^;>5w}xB<N4b4O(@^RP0lCELQ{YtoxYT4DZD1W|D-07-jm9T$OK%`JgRuE~)7tO$&=dwK>fpHp!9szzPm%R`oMI<IJCw2=K<@5t#!?Vg%?ED1&=N!ywaB9HS#y06d|xZ9Qu%eZL{_=gF~!9nGH@Z31Uw%e2WpCER_fI&N-EvIlCo*uInrYVIl!&x)4;9|gKfx6=o$w*)mfX&1tt7zeo60&Pn){`8enJ4*t??oyC+8HV4{xVes!2mxN%7%qVi@`ECu#e{&&zss0UJSR(FRzJe^Rt(cWB93)68C2i&WI-7@D9f<s?B2<vg^8cC}fTWF)OgJd_v&d3>rHfZ(DptE?z&%@CpDt-BK&veRO1_W%s8_Mt8e%IiN6#VhHG+;S9?%zMcJbe!W84T6;O~nvF|9tlsNUrdz')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_min_heap(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
