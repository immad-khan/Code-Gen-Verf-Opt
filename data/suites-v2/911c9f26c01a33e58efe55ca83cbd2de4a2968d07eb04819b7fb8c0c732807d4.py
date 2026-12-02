
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_kth as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}>nONbmrw5DfwXLeSRfHANd6deysF2N7Wtf;ezX?0j}O`3$Th>6b9v<YF;BCCT4Dr<y5L<AwAVDJ*qK=2?63UkOs1i_=(5VEL*_TWWw@!;C8YU}svRZn-!<xO?HSMUE`z1m$r#u%Hauh;XRrSTkO0RZ^SCIB=5OagWcRy6>8)dbK20LN0;3oS-{04o4kekyqpK#-%CILl`M90YI@z-kVXNg(+Fz*{+8%K6@b`KGW+LAoFS-O`p+Fa`C~DF9skDXAN$Q;ax|hN9<tOzkyHQs$u-tH2?xS!`@x3g;8%)vGQ6LE5mn2Bo+Hh@y~xM2d2Zu(M$+VOb154wK>L=4N&`xcfrB;$+FM`3n2uKKf{SFL5+rj(O?*=6RlkM_`Aa${zCRuY=XV=c$nTOdS&ri_`+SZrrxVFok0>0wW~PjMAzowAxJ%x}QXX*>3f5<;5&*4W+H2U58XTpoFy?NM#|^ZT!`ZnRkCXzjqiv7i><y`SrpuK6C2v+cvfz7+&9T`r_dEvo8$eYnN`cul>2B8?S78dhLl*`OeYa_TS$-c3>D^t<8RZ_1ye0eq;9UiCy3Jy74gF`QyG;V<?o^P1_&1pCz-TAy39D->k1~duh5GYJ@t;KeD5+-v&@N$sc8?;gLmxF^R$mF0-yG_W+q@wbSOuY0{2Glg<&GA1hTvJ_O<7nmSaosjTb~`ZaAEO1Se$m&qd|W0EnO$vi9HxQM<iz*7Z|>nI<1il@4xn+^|MwH<;{A=Y=Pw3+O`Ra$SEFz};$2sidB#KNvw0T!@Z!;-h?gl*uQZQ!WRce$1hT7%x6z5DjRI(Ru5wEFYQ&%UyFc%ipy2wW_PSF<o)HkRo8Ko8eeq*v$$+ZqWxqX9K<aQBDA1tIQ@C{hc=Y((5@wjGB`g*?P4-MO|xe7ICKjK-E6u>x)~<;J$Ov~ua7`<v=`PSg$7O^ZLJj3@Dp`6VgQ@Hmqrjv~5U@cASxwmfvZpD{M+l-<fcTWS6>(bRL&`sA;CFWCS@N3u!2hXHn%Cyrv(XE)oxgfQ)!*vT8H`hU#kFeRHqD!T)xOBkbW1XPqh1d$z-9Xh<3?xDI7^UvcrJw(yfT{q}Tz<v0Hlh$_Spn>au&yuk-OJ1)uOY+h=X(}-(bIRYz3?ER`iH};?_8OK(4rpAY4glZtQzrzqkoLMM4U%pNw2d$R^uX=kUFvl82;RT*-#>ntp6|w2e*WyPFZ%oQ#aci7aN^;v_PX-142THSDh^_Pd&pn!8-p5q3b7(qP7jMhe*NhslBh3uU(YW=LiA7XYbh9s^$t&Mt7dWUp=eO936XCz+))-KxS44sEIpRLgM;I}q^jIh)qA3QaiA+n2^sz3^LqfbD=q$g?1mAIR5`?mAqO8Yr?4XVOQbp7u`c_fbsBTWy%z?yh?soKxCDVS1;OBlmYFr9yRSrUn<MptDhvak*mxo8ql!VPsift{KX#m@ZT0ODcXNwb;|}lLe3Brh7(T!V$5c6%sbhlp6Kps+no&i$QBai1NE{N>und}npb@&9#o1*zzW6UR?t8e*BSZ)1Q`$Lo=6Wb7N8%gr?UsXE#x1*AXl^1Ws2)1563shYp2N1}x4ZZu-iP=#V5qxn>+DG^qO1B|;Nwz=-%ma)F@0`5YD2XUbDb@1+2c%&^*i&tDGl;46j0dj>5jT+mf*i0#3-z$+gmjg^Z%}V>BIy*Qi(ky`The2U}e7')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_kth(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
