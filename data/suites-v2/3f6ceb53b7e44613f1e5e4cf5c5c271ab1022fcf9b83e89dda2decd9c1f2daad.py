
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_dissimilar as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~ExO>Z1EbUpjM+uby6N>rLswUo4b2x&RcP+A&Fl?y_uC=#L)MBD6Un<h=#QA34L4-~|K6DNcU$6k8lLqbA)Rb2V_0b6n46zvTOPAft1vv+Jik3Hj=-Kf&*#D4GDetv#m_CER`lgTu)k39G<*UQrXdN}}j00q|SvxXuCKI^aWRv_^K%?C6e`WGZ80+<ZN3kWF<!>k0Yy)tht2N=A+iaG5AOla%v2k<zj*$v-E0KEoZM|tZwH0%LT2Qa2`D$1F#70J2xO2M!cDJSNU4VKm01pqkqVAw`US^Gpl$}oMHtp6B*Np<X9e2rq|rdjB$>H$AG9+n$Nf>C;V0tv9S2IFYlC&E1W9QPw?MN%~+LN4ql06YocI7fn3F7cWW`$6cR0q_i;xny!cpic>O;OQSy#(t3T4@28wrH%d3$Z8@CHHhi!9cFrgUP-<;ltxIhR}-5t7VLX(Jdkd0F94u!Obnv~{!?Pprh`%ZV`2|sNBoAmsuCYf1C=nKn1)v03xkHonRteAOsm3xVj5cc(lKb{jXd*s(~7~8xndm*G^uw6zyg4a04@V)DKwH$QcD(s4+C^6C*k{P0J8v20GLsyVxDb|cSUGWVr_66(aKgmQjJ3N@RW~D9UIk@daNHfO(C(b(A0?1NKDx;^=3i<vB$w0Jv=>uB+XryG`r+Vmn?Njt4rElvfL#dXujGdD_wG}OIEvNtxK+V$$F#ip9c=l0eA_(X#g((I0fJWfO!DV0|0IG&jL6HU=F~G25BTTKSj|nA&~NdFe{i<grxEI_w&sgH`dzy!j<Ma{nsxnU2XgRJN-gy(_d+>_bctSR@=YA+Oo?lo#YgFz#<pUoDkjVu!QKcY+YQw=Y(iMf@~is<MX0bBF%~IK(dZ7R#?`7QIuLHbql-rfTz^5f(28NMf@xhOrUI>fDK&+R{DmPmNu6*uhR|eS6hCwv$4MHZ?4>;cmaai+%L5|of~V-^;=v$a{ikz!s`Iu0`P`9*4PMLA7z$Y`EBk}b>xX%><AB0zO&hUyV=jJuH0Vf=dU-{I~&w|t-_Gty8JZ&%K)wcXrqnPg<H0^;xn1;X0-V<vSMbu!`}!|MLHkbmRe4p0aIC)!D7%>li?_Ej5DI^tROv=8QRt+*WJU8gW7B&rHMC}noSJGnHNZ=5iy~g4o%`#k2h2dYm`iE(WVl27So2Du9mA{wp{ggho8EE{lb<Ev&j2*Vfgm|ybIuc0C&{c#DzoCHpMC%2@hb!lIT1Q=S-#pOnn2jtunU89A_bK7ZZ|a1|rxG)!q$6&-!WZrJ@DKhWH<;ygU`jY>6nz#~I|$4T&ljA<HpEL?4l@${aL#wmMp0G)iW8o2o9E&msK9B$6U!!Xvw$)vWofGOwBSKL@^_0QfY60x5@0bwR>&9%;0)JH@6Ri&T?gLKd_0F4()6U-x8OsT5gEN7~rxoOxC<JC`$;T}=hU+bMftwzjSTTTBww_c}CdwWdluTZQyARSqljss{mEvobIinkEd4I>F&sTvgQOI(dm=r2f;Q&U&!G<}bQ)JUspiz!!n=tYt`ZUD744Rujf)gRq$X5Z09})m7_%JD6!2W0Sn@#bg)3!KG8}pc-UdDQXBMejL6PU2%m3UQy0(y>@@`o5kDn^ILx%`TFL>hp#@|`mA>E=>2mqKipbu?YZ##Kd(I8I=_19=X+mXoTm%^4oH6j@FRfl0sNq@l!${8oF$|p<BBh-3DG+^l)4bI$)TiiQPCU;o1R0lmQ_;q>gq|ZYoo5yrkO<w8a?^T31lWD87(kTvzwJawzs#rY{!`@C#T_fXylM_Js~!<A~xB2<unwvR%YPtgxS|Yy~7gS=lov*^A`Y&=C=$AB~7)7jp#0YH;Q6GCUrMxda9ZMVf`^7Pc`6!Y_(?Jr^H}oF3TxFip;&5fJa{Upo<?@8tka_@D8@hUOjY+{|V#b93;l{;|Z7a3A12{m)uzRgX(UB4!TSOI<C-pJb3yue&(~vUdwHs5=b+64TFGiN?^_gNOq@)-5!et3s%Po-B?Iufjc#_kRrQw#?<3kheEgul9qE0Yz^J?ARHA{1yfY&aWVa!LFt044Iav5>!FUWs*xpSt#CC!2^X2Gj0cy7QIDywC3Hgn!K^ayMF8Xh6aZ{P$G-qdBrK!&3*ChGzb@rdTbR$Q&1#_PfUa%ANb~=C+M<pYQk7$}{<u4eTxXMRyKs{REzs?{5sCP9VoRI2FGgiNyp?5s(A*2!$&28Gp)1x{OHs7DZ2L90K69(?YFa$Ftxj?>4A=8XUT>sw;t9(kC1W{6Rt$%!iR@UQx-XVmb4U6C&~FM12ZH|*wz&?ZdX%gswC0;G!di`C-wc+6v|J;2N>Pk{N`XU@xZo|qqg$RUglZ$l#cCodnmLXpxuXK6xqPIRHH<I5T&u2)y@`exqO5Ctu&147x-Hrn4i(DfQLUpcd75MDWx2?Dncf-H&*mV;coqPvpM}a2QgA6RSn9(&_UVkt7dyTeh<S766b=)t#RIh*eNm%|X>z(qX4P4!cc4k^Z)!qgTHg>`;jo|-H2R>?WmC2=c80~X&;+H{!M!(nmg{~$=uo2Dp<1HHF;V$1;)+=<i4RJ@Ud9x@Iz5<4fNWGCYsImE6(sG|sD5~di+pOysAmi;h+ZMZ9D5m|1g3bF`QHdPYC<ReB@!h82aB8!C{n#d4JVl9t7o20L|sdJ{I1}#As-S781<}*%3_g(V}7}s3SN@DDvXGE%vZHIkFtc8Mg0-g>7dK`B~^5qT}hOc^Ph}psd>UXzhvn4;?$T$x!hc~$Gea%PaTS|sfhS6eXRoX;c<<2g&2QRZ|%pWMfs+Oo8TO-zO6v$cMY3`$#kpQ$9LWIa~Zi-{HqsgM;(4HBdI6DEMng*n(7#u4Vu8QvB6xJjfm&p1o3SU7q6LXC3}`yY&9(}Sv~&_40{_58(pt)dzw%i>S+Rcm5}Qf+sZ36r?)Ef4BW*=*|qRdcE#jhZ2SKQ2-$rI')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_dissimilar(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
