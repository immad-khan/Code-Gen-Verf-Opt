
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Split as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FbO^6*u5boXQdz(!*n<c9#8?$Q?Q5F>iK|QGW`#gwx@^}5kAdb0c??Dko4?z)s2!a7Y^rBuwJctJm;z7Y6qL=8wMelP?jIwCfsp@p~bWc@J_sq+s_RUOBRrgo_HM?<0DYZJ-n5zD)jVe;YuW}m50LVE&hCtxy8r;+HRKo)e_r~^hT)G{|4j^+tcEST(4-fQQWBm+}Z9rx%Ya?VH$b!8$_V)PS*49?3>;}ret4j^9mnW)U$XD;SPxZM#&a3m-Zn>7H;Z5Afzwisz7n|@4q!<6dFW5qH3iuA2XLq|K=5Th609*!d9)qpk4VMqW<)3hQGb~wzd*{QwlW=c~cD@8;FOX#*D|P1ZQgK1G*WzS#U3>s<ZUUo&@Ze|IFY-MK<QUvLULCP`6c!%=a^q?H?gQ0HirXqAi;F6}i^GF6oYz!c;0$58D8P;P3^oq)OMqP3un@uq4~f|5J#cv;VRIA7TDI6A1jZ<qcv$9I`5HhOzWBgwp8*~(NzBe}V)oLnMQiq<EKiJd8UweJwJJg7BwWGcwJoMq;~7r1BVV;wk{4Xn&~HaQ(7kqSBnuL;VJ+zDE*2!gjZ32D8HL*+ZK78I_ccJSrOWG77{_wp4$UJy${5Souj)}o9{_T(>K|pYE#9GD3;B4Y>+Nau4arb(DB<FEsOEE2&@(P1m=U>dXhxWFZc)~CZ>{s4&ESjoLgu#v858q6GHsM`EK@R&I}x{CmKz#dpD=8^wiR=i*BES!(>omQWG$oPR&#b4&8wny<6=4WEvcYZV<DKP)88Zeg;~(iFNQvsBnT#)bwJPK@z@VqB(X!D8$^ULB^T@ALCJNmvi^6U3Tu`H!88&|BV248p14GdBo`ZIg)@Y1^PuV)j22Zh7=e=X!vw}7Dhx(q-LoT6!ec-lCkan9;FdBO=Eb~p_9TIPP-P`dxm>{-z&X`ZzAhV8k;(VHE77MtF`l(xr68)?SPKIG43I+&g`yUqlhWuqD09DkiEHN)J2@A__9?-2{DYeZeqmTkXA|vP@M(K}LZ*vqG|(>i*6rHmXDtN!xfGk`a47F$EG|f5>-<*RlbE^JsZJxLL%y?7q|+j{R0PJI-b@w(&v$<LJShW@`9g}og#1(f1$*MMtA9BCqGEGWR<HPyU7}yM_xx&hJ(2HBbFqGfn7`U!j@Zm~v!$W;Za0J4>}OEXERxcaF8iuI>>txBsr@pdWtR3Dkk>P}3jLl@p19Q!ZS@V(w6I^l3qmm|&Gef<-U9MAo#q{xuPa$tdkktXw8A3|E0ij^fMp0Wa(g!g<kaZ|K8=njqH{jE=zNd%dsHQt#$vOBe&JGOQjCp<JRCTLA&*NI@5^w@V)jH2(%My!n2sUDgsWH_5mV}t0GjLkYA)H@9CEI+Vh_?Xn80-(k{NxZ;^h&}mnJfl6SKp*W$sLd?TLbdrr8M%d_=Hap0byM=g9*d=XoCk`Gg?*v|&?yTJ9BJ_e{&}!w6qj&ho6#AgAh5xe4XIPErv=c0xI25l*Y~Qqyu+c75hMmY3@Y-17eEGkwz8na1K-KWER{VSMEbSsY(|QJ1y5n>PE6n)9YM!LTUsh}=x&+9gD3-52QMm$Q;Dl@c4Ld3tk#X8BdbEEi(7VPxgZH|0-oO>j|teL~xi7{sDls`W<=-;}n_`cc-`4K(|-rX$HB`OmKL$uK*6j+GbiQGJ5p3CA}rG3uLMhR@l2n9RTBZNB}}HS1rlq-}o85EVbsDRMCQG5<5bO@F=vg0B6&N~ls(17>2>%x-zZ7AKfD{y=I>o4B=C#KxUx=u#?+eI+y5p!_2PNOn~7V?^=oMYAymv1oP}{^T7liXrC(Vp{7m3QRpijrlJ;^IaZuSr4o9RBG`Ozs^ZEH#xleRQ;#ARQ;~w%l}$@9LTRgFfRVqqWFXlndRk@9=uIsY|Htd33OEU<1t-sjEJcd{X6|aJNO@@p|!j')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Split(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
