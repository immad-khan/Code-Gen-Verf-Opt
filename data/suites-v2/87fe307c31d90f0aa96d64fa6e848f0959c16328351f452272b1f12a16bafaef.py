
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import square_perimeter as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`g@dr;I>6vvmx>WVy-T?h(<<;{YmJW3vWV@w{~2;nM@ZW0di7L@`ur7$!@#Ss*P3|I#lv1!a@vKppwQyCedrLhGSP^u|uR;NUQD3r0YotyXY$K^A>@9*Aw_MGoIztKX8L=tK@Y6Jf)4%Q_EmR0{hky;mb`o!M4xRNIYlK=i383z@6rev;oY?m?N%s4~}C2F!Zcht?5aflMi#q=~o@1z^!@S;#Os)nA*Oey0KD3tWVvMZW855^%*D4m}yQU9Li$vC_ulmL0aw3E__aflE~?1DwrS;s&@Aj(u{pSJ%PM2$eA)}}Z2T9j}P0=Y+j%`}`D?!Y*NJyW#hGMZN{EJc|%<cY$%tf!ft^{pE_(5he@V#O`DyX0xnsf!th<wDVAJNT(GycmZSLUAv4)St0+XB?u1;<91;u<0jn#vxuP=f~#y5{-}>1d^NZ{x?$Qr9a0wyet$imoFPf4?@%kB<jA{#I}>`<cvd%P!yl{_YRLk)CeSM*T})tzg$5<Aj+I#?E8)<evHE_LNQlsB5G3L9t3iaM|{Whb`{hOfz)kn<qfUu5-12n*_=I)s2&3sAP5&&vaL1Lks211zxPAnIVrr0Kpb<c=<hufLvTKVIN!3?dWx2wGVtT+spWz8j6;BUH_Q5NDt)*6UDJ(`3b+x0+^CSQ)Tc~977$1l@?&Odbpw!71d&sV9F}rV>cQQILjC2dpqdDxn&sZsSl*<u94smCsmTE!ArK$!`@nFbV&6i>AzUcO_pA1QR|h^qAU-OMOU%39?!!1F3B|DUo?H<!k8ubhzpN{=CAJA7Kp+uFE~W)tTkXp@sD<)Tdwru~&W>?V3T4{9>gmpRV9p?rITIx5x$Ec&{f9vM@BQ(n1Rq-&;}Ak3Fx!8&t`X{iK<e?Ka_PwNHkhagWTGB0#d$}chn__sJ!{@**wQ%zzZ8M|(j;?Uu5%OQ8iC~6tv~Z@SQyk2fplh=`C<AdBUAx_RKd2nqG-#Xa2f(Rtzm1O>5L1+hCpK56|=2t+ZV70f$SN&S<+nO0SW?9c0DTorDO1^nu9NyH1$_wP8Q6mIlLeg|87@F?PG`lfkg0{b9ls)JMdLOAYYZ%mYY{)iBJUuQiXV#f28GYnA`|rau>WlA}Q0If=PowCe7|;huYWl!D$HOv?C?|Jk<Ka*9(Dsy*yI-EKv+xg+N?&x+5@oP;bLH_z7k4?3Hg%tOk!F5RXn)+Pl<ThF(A*y-@Fy*P^*JpK%Bl%HeO?wniQXA0QAPe0@3k=!Mef8HWTiZA)7+_HKqR0Rs6F?9iVJYmfvp4k<$E-fJAaUJDsTAQ^SP&~#^M*8;{NR44;S7Y(&G!)!tzv&qA{=;&-RKKgXiTh^=~kgR-lFY5Y?9(;yCe761%<E!~;&^HLAZ`_h{_NY>))EwM}Qk`8~ZK;Gk2xL!HnWZ?(06s$?K8w%&`R@HT@G}DO^O36lg~~?QgFyCl&ewb#oDUU4AQiiPs?cz@Y*x*|ODG!>8fM0qEnys(P>jQC9we`X?m!^j@xbX;@~^qj?FgjX+k+c&c5IZg-w?pH{{n1VOhE')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_square_perimeter(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
