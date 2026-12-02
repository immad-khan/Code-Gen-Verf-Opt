
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_even as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DUJ#W)MG`_Q)rlo0;HYq}kSv>V8kSP-q2n7i?7A7`NOl%0o&isRj1qm@CF?0bYBnBjYK;)SL2?p@pyN`Fa2~~3TT`;Xwzuw1t_ujp)dp>`C)ai5*x(t#i3v)1w`2Sg#!7+nLM)F6>|FF(%kF|!pAtAgef5gU^lue%l+LX%Hg!1+@gegQ0<PBNRz}GE|sY2G1opPWeo$bRKE0C!%>48EUW&vwpJY*Db^RWVs)S?9gJ%Aa4>;U9-g~5ja_ZfTy@PNTXfJY2IW^j<5Xt9Zvm3TjZ#{eE9c!+rujwQXSSfJ^lWFhCfFLxtv#}W&b#Dw%<^(k8{5TYqtEKs8<TP%>I>6pP2Ab-kWMm!ta<zv}NuPdHN3Idhb`vwsTQw6QiAlWl09~lc6!aTl?Kq3z$-aw)ZB(^{z3M7s|OvjQ>NG%Jjk@tMTo3U*{X0WsHNAI`Lx2APCy=K`Kd-M5Xv6$z-NjPUe;AC8K*Em6HL!4H2BXr{#xfrsJHCd!nWIfbC>!)9g9Lk*ws}Mb`34bhc8=>mBs&%#KJ$(7)?d{p>$H$A{*8bfY>cxr~X#q7XB`F|^h;J_?#GB;jvKbYqCFRsWDJdt(naW{Cmot^aj5udXIt+?P+HfARA4=>XUf8l4E8DQgBPt81RK-)WI$wVOaPRS*cdJ+D_YcoL-JF$kiIEZ^c1<C&)}7Bb0-%Fg*B+{rVVx?0cpg5G@2uQjZu*MReCh;sPK%w|GYN|x$i3HACdFcQiCKAjzbWl-?sFg{@txVs@NGE{j;JbH@}SX@99o1(4-)B9wJ&vh5MtyeTb<7TYm76EA&#<_z{=_)2m-BhJCOVNrAfi+_0Nm<Z=T$kmFk1SMO23h6xi_yF>?y-_}F4*jdEEd2}{jzoIi?^V=d+5vb2ODw5fcBZNP&X7Ow6$bdt8HTtuHbko9(*r@2mo6F8m7m-97peohN^J+&b=y_zl&JUjdR^xO05S^;+FV`n0$iE+tq<tbVZli{^$SnNf(litsU;o#WjxCop5%71FC#0uAr^B`R*abKgK0%>an1I#$*t&c=ncg(bN?g+{mttUqjv5Xx*kC^WWw#v#11rhToVcMN!ZX#jnTOH@tpxA9suw&rAod)KruHlnK+gJy#KDf-F?S!F{11n_@VdJM#>nDUR?2ImcjO2zGuY}C5Kj+vLZ~43bJ&Tj#*uUyt;ufcZl40-iL6oX@*S}u|RAI4y&?y{Ss^8wbx(w2ECB%o6a4(^#9>CR4->Ya_)so!?06}<Cw=CZnrn_0HBgR2U!7{_roer-EnkR6Z)v2f|$t-7@u@UcF$l-w!h7<Zaov|Z*8;FFPyhOYMR8dvXLy<4^BeS7)(+k1dnu2^)$vqUoC#m6bjTl!4>ZHaiL3HEqRos2&5^1F?UMirdRZobUFIqQra@SW2sN3ugg;yc%p;}+zE+{Eo1Kp@nK=iGW!dFoGwk0XvcO<+27BbWsqYI6;#z*8l3mZx`tT7b}*SsuOE%>eZn)+86FkZK}=sHn0Del^q&W~=l-!D3aLWSCfV&Ycq0oAu>qPvcd2R4k?UR_qOe?d<r&&|0}P0|hvx_(mlWJPEW5m_%R&nK-CRXO#J1+85ifKL8yOhVoTi;7&Ic)*6+epfwS?+%yP6aEG)-dDK')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_even(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
