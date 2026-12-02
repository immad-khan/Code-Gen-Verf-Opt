
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Find_Max as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DUOKcrA(0QM{mpmw>r6r`12%kf9;Q|sjl%`UWk`ziBp{C(ien}ujVq1vx4jjUt18}T_xba6lAdaXKHzZCRQNx*NPn?O6${TNXX6?0i?Okv7z2-&HJb%XH8GGy*&)VB>GR7vW+XJ1Sl_~&8-55BzQtAA96`q;qH9X^0dC4iM#H)3{OpK1tvm9#>vX!uwXT1iLRpVt|Ge!+*aG=6psbM#D0ECPc-Y|exm=$|qaUde7`h+sSCXf!ArwT*}l2i==1Z7PDsM^LyD>7sfp+h0Rk)Z|7{RYk(4yZo_0FZr-avPH8qTdbx==pbG*_{AJ0343@;f;iSc!zOrjsUm|z)=9lqVm*|hMq(ThQ1p1z=?CZdc3sRF&V&`AeYo@&_a|e5dChf9R+X?fH53dP+#vjfN>Z_pyvY>|0s?zkn(|wKk9<r_{x<)pr5LWhOVNSL<&2sU>&j_q#BrNV(Jjm7*-HR9Sc$;m^zHjj%4pmRLJ4D0!cb1jWAb(U}jMlxEhcK1hX?HOulz7RPa6~0Ne-QegF>ucn~xI+WKSJxl(ApYP}7nQVRqS^*vB^+K&vRB_kn<9F(El-ie~v#R1WpnyN^*WnGqYkK#I5@G>=9zhpWyF5(<*#o-{e*^fQisv{gJY3XL<AjfW<bGD_;)_%9nKF1XugZ7%;h|(onDXsBJ$U?-Xm}Z^%AuQ*Bx0|nAx^VKPQ?r{+)>!$*fjF1|kZv6G1|v6t0xS;gWCq?`9r0{D>j(;^9Fn5#QF3pp@i}$aFAgD{1&@hyp<8i!WQP@|JA#e?iZ^siikB`o83B}0+W);qdTm|;akF81%vL!Idd*j*>|0nZ#V$d%mQwT(DyU4_38s`OUe6E}$AX1*vfpNUNVaZf=vB2uYNlBiUKQ$MuIP>;OvBw1@+tK0zKbvo9Vk=>Q?syRdL(Ui?x(;0+`9hARJ*=*>caH&lA*sUZL+5RswrM^lzW<c(T8LR+#CZ72$7bwh}^BhArwI2xCD->YPlu1D6ZCY`^?ct-T)PuEtZ<q={r+n(E{3!GrbB=qeaAi#&bRk#oKvjbMfK7|5=>!AMfP+-)`Q#$wR{aG82~3@sKcY?_cZS`Tur65Me@hd?(!gch>$pKmE|}Cw|?z`bXuL$F>%xc22YhzdZl*#8hy89t}D0<^Y@q04xLn>G`DIy#)Yg0EoSNPXKrlz*zuKvAs=!_h#m3taGVa)>#*hhL*9a&=*hTF3Zbo9rcJ5(TT}0v?UoeA5v0;%U!^$9%^Fb`!Ri1X(m?W35S)?rBwuu{G$oR(gJ7)V*JGKMcrdm9QgVcdk8Hz>9m)$-8eIO+~|<WOEx;LOkPIrIUgWHU@4zrW|s0<0M9WNvy{&Rcmcpg053A8vXo7c36*k)JF7nB!sJkgEt^zP3uXur#>Fw=mtfH3@)QTWLbAo{t}9eh)Z)_WXN4obig>F4)?(AJUv5eft_!)(^^k^t9VY3~a58x|;@u#g_d0+Lob*d-{S*)31+Em0YE~5eo9(j{9JF6!*=|-@pN)@+f*gdiaYX>eE>{uAeP=giFw5evd;M!C2RA6&4IIr~I<P_Mp8MGrOTD)Myv_7SRu+<-3Hq1viojG6$4z&qPbu`p)S_n;g!i;G)A?WOKyD^h1xI?_(2-uh7P=~uPm0Hh)zFb%4ISxKcaF3uhiLYg84w3`IAo#xYn^<3dz0zpv+=CB*JHCMrrgbOcss~7YvOp@-TKMPhQeuuq3I|uEJO55*TG>WzjU4aSHg~e3Y5PQAJU~<<CWRD;)^J)f`+C{T=URLyYckw%>43|GwtSU%cn23FK%q!7?^JltzEwS#_YMXi&xsi8?#rYH_y$_Z@j!`qT~;Sw1*j7fi(C$=!RZTFv%F}hHwri_$~k*mwAsdqqxlb06t(W7MJ-Dz()W+2Ji`Es<;eYGFP4FP0R8;gc0e9tAh?Jy1+h7YYNIh9GH9#bkliPlER^;dA#MKPuecMPm#c906u5RGjb2!#7H>E^rAT8hLGp%MD{dOKJRggT!G0@Sxw8*pIkI_753jp<2U&v7pn+;HNoq15P99(1-$e*$aCY!eqkoMG4U;87Y`G`c9xj+t}^*J!$J@@i@WuOg|)e5ZwvAG*n9zCi^-n=w5MO*h_2R2*?v5@8{)zJ$ukH>ldql8HE|ZW9YlUb2RX7|T2<sZ-RX$NFRWy^L0gT_NiZDy@o?6j)P6~+c(7Euk?aBv`U9czSIUo=OL%$O(h8dZK!!>iPj@VNIhR^Y!)(g7sc&gA+O#eSrhWy02UEX>GJ|01Hvqm3bt+=Uz60<*fFA(-h$<!oQ>B3uH{!?*Ozpe39Bs2b;;srk7{7p~#pe0}W;TYzwMWfcPO>97KdRN0j^e~mWZBz_`kC=7bMEiRIlmN>3M-yk7|*BamZ@r%^weSiQIk_Og_y|>v<g{QVHhVQHDqGSx<U-jYOQKR6z+&-!c9)0g-|ZRU9rCspuj6+NOX5IGQM|2Dt4zeRSSotxI){%{&dGdeC3$Fl~5fm1H6_Zo4Rvp!zSa26$XxS9i<+PYguXix(T@L2a~3|!$F(DlKK^mE04K%{+5<<IdnuO9>UYR!K##fi{hO4;*hPSbn+&=B36`sbHgDig$LKS_R%nJS2zje>?s@qi^r3ibE$Z>B1Na{*N_!ucX*21?6lYP)+LzjUS)jde*rq%{Q')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Find_Max(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
