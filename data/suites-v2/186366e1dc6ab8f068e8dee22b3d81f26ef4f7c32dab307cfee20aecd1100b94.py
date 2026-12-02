
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_match_wordz_middle as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0=}J8u&~5O&DJcA`8W2`NHxq6<PnLW)9As1Qbo1_=uZiDn%^5Q+i?#oZJT3OeZE7bJfpe}w!Q_8z-4vyb!M`C>=P6}E47XLjbBZ)azH@u}5nZB1WH$uC&=l6?L6`546DV7uQ_(l*3ND(PuSH;RtL@nIAZ*#ba5Pky8BeIkwGSiZywM3BCvLiu|jg!~OKAZq_wXm=)^fUmn=gIZi}8)krcxD3Fwaio)qQxim_Rz%UGaEE*z^$Zv4MMw;`ElEdCOy^QjQaFX8&BG5~SNbf|0J#Gwy^)YCb+hGwt@or_l-}U7gvB^5Bozmt<aq8fVPap&;<xfZ6(}%T?gJcI%kqJfZO#Z&V)A2EQHHpKqjy<?`7Db>&wxDTKm^&_@Fa`GPtC-Z_nUfHTXMwM)jI@bONFL2`BpBXws7!!5LugHV>vNyrdo^|q(}%bNzk?cQ1vS)mk^N5lM2|xmkZ9%V$wu6G4W?dS#YytD1lGM3T+5NW$51vw}VPgy&?Ky8FnIM+Krvg(+Pds3pbcsjBOu(T?vv}9mb9qx*(v$l>98E>sYz$kX2eDska8g`8z1fV(e*Nrw8l6K3UIdrD<X{XFZ+CJ0%v*B0JTIUUpOh>rE4<-3&kLsQob_n_*-+qc1PYeKC0$)Ch08`cHp!sQ6k3#XCZxF+w%oH;oUq=rr>V@Nrl&rFpMieVIKDqTnc6>$~t2^YT--vDdu1QfzPYKHk3SA7RurYig~Q?WJeQIxw5J7HP<=V;#i|a_=ihTRcX;wQM+oOnc}&z^^^&g8RDj5;WYHnAP!WwDEs@Rm*Uup>hcbj<rMq2~hX?8j0o(7-IfaD2kN)&YECdb>25!kyI<^DMcGVAIFx5*{l!5_xXIk11qF!gasOA9R5p&Ct3`^-2sL*;+`Z|$WYZre1+L#e_XFRAf+c?0U6H;PPmiz3r2yqfO%8ww@cefkG+K?y#Ij}6|Maz_M92fTw?Hfk*q*9XAQ+AUy>eFtc9rgmhrhceAy+&c7^e1OA6_APu=#)?tcX>DQf=#x%_EV')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_match_wordz_middle(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
