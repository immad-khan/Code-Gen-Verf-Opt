
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import otherside_rightangle as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@tdo+}37<Zk<Wf+lh84gpLOzv{2Xg)bh)}`bUTRF`-d|SHE7S@y^<=({Zsi-ARWy!TYg~~40mP?YmjW~*xBFkDNm;I)r_j@z1`Qw}CocH%V@9%kj&-1+R*L_G#OiW+0TY~r-UL|}`i3e`^yd^w)yB_B7c}Y_EkP<G5efp_@rQ@I06@^QAf0eW*C!2t!C9D*-WXNN<o4D1i|0X38V*cs(FL%jcU^v^&bMss=W4RagB`;@nF+97fX695BNe|Z!G0xawEsl}Kn)eO*cHdA}@*?CilQI}+n!`kR0UQ0OP#|+jnngm&&1(4;>C(_f8|7JgmN(><ZzK<G<l$MAmhe=WgmB|4Qy+7txFlqg>zTmyS_&)DC2|-{Z*7zq)gU2;A0(KL1#-|vCgHvuUXe0_F4%EHazkmRBNYJw8&MQ%v7lhuN_2&JnNCdOHI?cvmyrQ++2{N<^{JZXib@lPKxHvv9s45}K%U2l=gNjlKwj>T^Swj<q$B78qfyf)axe)>o%PA4oH<V=C}=(DKgJx)RwE(;T)JKEYV$qjNiIpvS1WxeG8m}@+YIyWnAAkn3&1{`XV%6XP(W-1jQF+hxjw#&+?A9jjIu!GN`3*9-L#9x%~EQpP|yJp#YtsHQF#HWQ{C3nQCO&i-~#CCHZSZ?^^-%$DCINB&8(9p3~SErp*pDQ?uMncY`X(*R9|FZIPfd9(J~o{h!$FQ8|K{BK%@?Y7P?c>Ifw(L4zL8gMd*T;fx#M2+J5q!(n>uoq&xoPhG*<CD0R8+cHvIx1YKYx`Zp>JxXB_0+0^Bf)cJNAhPyN4?%n)PWRNkS;UU#N5ZSq~j)dr$Z|$vkq>SM@>}QuOk1#RZNk$_m-&LfKh<XH&?;5nTx3oc1>g?n>`wV*pjC2>n;taR<sv(pH(T@xmW04V32)Y_cPhJ#9X%NLQp{?I{T^AvM>8-S>-?CIO{8~cRlwFTH32ACm?=AWu1_>}58=c=xfn*${jP6pgfji)GEpO~{0Mr413oxoecFNwybr2DiwQ078Tp8u!51x-vD{s$oMcW=2BNHjzUD0ZYpaI?CYK3S&7pO2n-a+j$_qv=HjIt0V1&Se$_V<TFo1tO=EP)qWKiAOwuhbC{)r5ErIdl-%goBdzZOfpDfER!j3Hr;n7gk-K^@uEg7YiXHFec}7GiORrlL16@V$&J7xmHCI@=k?w)Ge5(fsr6aML1s#!+Be>9=4@J8iAKVf<*EHR$PkYbdwwD7#?9X*vIQ%ji?vUut(l5=6UNVAZ8u&=bAA7IFVfk*YcO@8cc+YAhbOXH5V<WAc#+t<%TY2Ds=FD8)tt)Gh7id8Gwvcew?oKe5hV5yv8W!L)StA(1M454>sT+#v#4B_!ZT6j*BOsdR6+yaTVguP*3+T;t7bk8_*=9Jm##7m~|i`LHa^y1PdC6E*26^rcM*ksb*%My0_%qETYvmijN#fsacKTT`to)ww+p}7pu^)guYS=MjB$72~i<*`ZBu0Sb^l6u;Gkp>9r)}rVhtEzMKlp-HHc4dASroO5f<^HJ4jZpl;lr`f`g+HXYGNpm0iRjQaa4BuGflTvuOnHIa_O!%5TeZp2)Cn|QOT${01^CvqIK#BoB#EA{E-wltB;36U4zF7uJ#)z;V0H8j#h5aDGk4^64;F^w^r9^_?Dyh%@~)hu+vwm%G(R>kBI9k6hXALF#2Q2Hz-z>IfV5m5|aBaypQYCUsO;;|S;DoyEZe|ynGl7xVv4U~@c)T+G~sD+RboFs+nLtD2o)*&<k5w)Hgw|epb%C5lY$S)U-h?lPhoK7fzN6cN`$H+uO3~CaP_m~MzubnRenVB%%@w!?Y;RSSn3hx42;K@K}RCjFsu{-VrZ|*_1qf-||7f>KeYPafSQtcWNQqyVJ?;j3-leim9E#BG#O{w<&f9AixMuR4UR2<uV-%AJriVch)?`L6+hvlG%&U7d<jI`i;-46zSZC~7)!Aa#RS%17`-y|28IlZy&ARTHF;2#(-qSZ=md{~IQ02!@L2<Gmcgt%12I)^M)=@1_@de()Tn+PK=@w&g)BQ^;E6hK~Xr4&W$H_#9=0&L~rg<#h=(5VKFiO*ANs39ZQeTYfO_&;5pq4N')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_otherside_rightangle(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
