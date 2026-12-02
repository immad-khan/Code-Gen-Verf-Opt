
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Find_Max_Length as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DWO^X~ww03%C$K9B?o49@?n>EoG%_eHpH7F`31jdsag-H-|3IXRNkvfQO1kd7CauPxCH+YmmMDXfC(0K4@-#p|ZcyM2}^{QX@tDf$is-EuI^6=d5u6p&p`qlgBn%w<B2yrI5yRiGe>k$C>D^{1CT_6F(UAP1g_W&#c=mWS9hQPD|!J#GzJw3Tp*p~H>IMSDDh&+(S(baUwMV$T+fQNDVK>&vUJOK9;S%58m5Woh2rvbbGSh_g^1p#s?J-`Me%7Ymi<%gy&m+9q!0z@4mL}{dkVv^=5FeZCAt)oRI`zSYHO&-oI7$NA9Wy}f+d4jTss)#glc}(LqOUE!bzF%ulf@b6jfK_;~LR1^CqAmeTd<4cF!Fy|P2}+iS(Dohy@F;+z0FLEs56v{8lQNaCVmONkXNklXG-paGiD;DUjsw^rOeKR?5%XgJP9Wx!03JuClt7*!OvzJ3>GDYcr*UzG<tbov9l&wCrz{*+i%+2BVYL`myRP0%SSSYcF(8crX$+|38VdLffK32rwMYgzKj7LLQ&!Vz^xobjV-09=DQ{@Ct|)I^iN&2FhNaBO^2!W{gF)6U@{YZ^d<b`n5Z)=K^7Qi-c*YzEua9tr1&s%Hh*r29f0Wu@sY+{g@_4xbM(yx5_=N6c2D*9aq-@4;RyeL1EF-rQR_Krw?50MsIE-$~NXiEvG&Ji}rpdqd@Fhy<Ez5dlhE)=oarLg|#)xXAS<ylb#+J>NOmj_MHOFqL2G7n(``n%$F#5?16;s}$D`di&656RV_&28PFR-gUq0E$oN>JxxFeMBf+&&LGYuHpX?pZLGbq%4Z2Nut&*_*?0VewfkPD}JXGzHHg0T$P$_XKK&${Nj!%-yr@X|8E;U&U*A;oF$PIb;+H)p8TjL-kvp)k6{l&j5H<BaqJlI1k`?0ICJ_B7n8Y=(hm81mJ=eQ&FuHggo5o-Mae8&1*Z+&JDT!`@%<q-N&Qt&;Po$c<I{3#DgAA<LM)^srRO``&A|}?VzHphL;&q95s94V@@PQ^LG>9?JbaIys$u&Qwz(4H79Y%G_Fo~KuSFy?nCOGRDIkb{5cp5Q{4<bK(T7;1S5$|a@Cqh(ha3l#+d+NvduEJ>NbW7bArVdD$H{&r;@c2`RvOS*ELlP=ZxDH?idh0xDYwAYkPSb<UYJPA-b(hNKz~3v2%})DH(Q9D<-`&-x4*Vtkvo&ZM)IiYRqb;Kv41?gRMmOvy$T}_DFlnpK2qLrhT}oUA%rDFzuY$)MYmDz4eXQppA&vRLmO^mX)NXsEt*ZTQ;VtNIh>;OdVlQ2{Ou3>PuWkNrL=U>nEXZl6+E1%0wpuLB@}e)E>22s`_Fn!+0*RxWVi};$13dBVuwI0Y%)llw(dBEk4p86RbN-FT9}&q?H=NbjbxOyK$9yuSNL?SBUa_C)^t5Gx=(R+L5*pzO4yhKwtFwlK9Om)3n+uQ&Xu<rwIZMQDPmUsy&hEXxc~XU)=lc!oAnW*o0^PSh;*>ed)8!ajNZ?PbrP}@fUYZmUijfdG_SGR&ZV=ZnhO8R`c;m=CZb(XEH5?r!(EeK@G>(v}$9I7(%KnwQ3nWqmrY)wAyvWY<@S}N`;DI+Wkt8mM0eVq*O2j4~E;L5C3`jjjwKA8m9_G6CMW?j!-c5H#5OY*j*iIlV}OT3Bn1&3Bn1&X$CD!l@ymrHHr<kh+vbE?Ot`-XSHNtHL%)JR_WV|IIP{`%%$xhp;{!<Dx}FZd#|>x=rr_s{cHo%gfiyhdR$n1-!0CZJ~Ga4uPJRnVN36ggI5Z%dAU^BWjtDm8Ijg<$`D-FDw)AdHQRNqog<NH@MeB!(fLtRg(Y*MG+(1_f1|u{=XTj{eowHON2RK%agp=(12vg)Z<VljpMUrhNDHLZMH-WU)sY3c_GDGusLf3+AP~%DyN1j>>|1oKU~VuM3g-9ZN?e#|s5iy5F4Dwwli3G>NT)>3+VB(+LgQ^wEH04xCI#OjCt%!#)G-jawbOh5&G$auVSYeIz6~?W{De+KL5HX<x!kvXmWI;OID!H#K~b%yrEvrWT7sflO-thl3bX`8wT~9sE5tGqoDR>N6vx{_W6=r0|4D*KPgXQBwUTy~z?iC*&|K{E)X_~6&Sd!Tj}>COb@b)eH@;uG{gyci#vB`a?VDG&etLH+HHJ2GQDwVktbg(VFBL(|;iY-%<<83*wzGeIo8<dc{AI^w6kB$hRl5zQZ$_29rpu+M4L$m0>!|p4`JM6T$Nu)ecWz%9kAA)K^B<pncXd4a`_ET5#y@Oa<US{9*Ie4{Fq><oMm%S6+&%LlK-r&q=61}3wsF=ry%%QYNlet^ngB=@gm)vuq53bi%_5+c;2G?zCirme&svC?2D07BYn`TRarcT}t$^A3n=2-J@RtY`qn|wmt`oI<WT^H&p_ds{y|x{JY0rmfmB~#^^*?^nySo')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Find_Max_Length(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
