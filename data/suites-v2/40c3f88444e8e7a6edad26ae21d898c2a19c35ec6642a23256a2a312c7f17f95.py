
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_X as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~!<J#QRE^gj0EK8#}!iU371q9TGK5|wq4xWZW^3p+x(0_m!A;twP%Sc_!gjZ&ec=SQF@5hVpBKOmu?^c9rH3JTMqqcA&fcD~>2&YaKT&fcA!dGp@B@Au}W-!vMHTkUC!+*a~lamzd85|Rs<P01y{#ztwITmn9V3jmY3y!dY<9G|`;<XECwe3Wi`dH7%y%lIM+#}VXjlgqp0a+A+B<sI>?0iS<9o$bS?HJrVANj`54#nLD6Ss#{z52PhFNPEhQ%)`m?@zLHq+MPTszVqn*;a-}a>eJ;Ty{RZVY<8`9nyo+i^NXKvc86>y%xc&KP`NXd@I5cZ(vjxUj|38P;Y<ZCZy5#8N}5xmgskLFUsK=}0hrXN<}`w!;We&sBA+SOI_$`aN~bW2nN8$fW&{`lc;qztr63RYj*h+_mD;>MbfBDW6qkR`np72M&0T=JJt}dPx1_wQy6s6e{)VYY{zzpuN=BGQL2T28A-2{sbW*$`VQT@2q?;V@E`zp8Mds&LsCjR?N-hwn2BvZ7?-FpbfwG`(izq5p{1Tzaun>b#Xd@IN)PgE%`I@mK%->PvyvpfD2;HE9cnFW_KB6~YR5g51e3c+7zP_*hkET5nyJp&&RTsN1O|-8Py|W<YmaFr?+!z5KBf#T;dq!J%J6(5`iuSgJCQm^|KB==4I+DGMW}s-YX9l1E^D##+uP}Yi5VopfiG{4~EIlx`IYrJE*Qa~X1alm#J1MOLMhmqab;l!|Rz``Gw?t*ByOVDf_Z`kt!rX*cMER?Wi;EGGj_T|$uD3ta2m_Y02ru*Y*7nIf*v_`U#Ht8luLZzF)M8fq?e3)CyYWfrjFKeLL(Ju>30*Zk%nZ<qqD{h;Dg5^Ay!*$uzkc@lFb9N$C<4ZPdP<687S=SMQbZnXahaF%;8~djlM%IK0Fq%9hEXHO_YYIgA~~A9|HF4T{`&34kPBN3&aZFWyZ!XTp{VSCJn3!z{_^fGhzL4KGJ-E2joOllx(6Z%Z(uPhwiWMGWaJ{JG=%0MkIE3{#ub~!$R^FDyxSOXh00#0&;~U^+5Dnf^FyuBrO6PvS)b$bamd$ta?y-uL$R;Lax?E42eJqqguEox=~~0_29mHm9jdxt|M>ZflfUnsyY=geL0w(WMl!ITvoD{Y17{<~YQ~lg_|ny=nPJ0upPGtiE&-T|WTF-Xv=-RpFQ~pk5$Q(>mMrC{(x1>Y0Ivfa(f6>vL97Sy6`IaKU#B9u@ocv{k%PU=G7so%lNRCa?j%BoN0-{dSPoQ{=@28|5&fODq?Rf@2VlqY&1{}y)d;|>Rwfcxiji3phiPjl<EYqNEG0tw3UMm%romXZMr^C9pu6>gR(EI`6`^&Z>WVLc#t+!~0Yk<kpBS(m0+=B)>nW&F>kE%i=Ubelgosr36&uvM7a_Qw^62AcEIBVw1c62~DH|WKl}yH=g%7~NA$7j2ra|Ut<sn?MwpSL7M*35u%mFlpkcJAX)#R&ZMj;&Pvg1VodUT8J#d=D&TEf$-I;vNBIFx*ZI6!zq`dhlXVKX)ui3E)3!+tzkX`|Ig9{D<#0WV~PIB5q}{DHahr)sy%-{Y?sA&Pk1WG@RN^`OPOJ}r8?W7P%A9MEZa_?K9$NXOc_mHP8Tb%|>?%a|=tSzWVPu9-&NvvhUxKz1y0%1U}uCi^8FveuYxdfF`cLi%xc>1aWq5_s9i&x^GDzK1M5xX}Y9Em$tOL!zzG>p8y+?Z5imLHzHkYT2cCnd~g^HHy;z=xWJ+j`zAMV@qmt0|lvfuNze-Gw*z-cbNZ2-H11vZpB4pKc&Em747saM$|X()^%8~Yn7ya)-kBkfBmta?S~8f2N!#!cwn*lx@g;Ht5*>s%wD{IRVQi?wrQ23aU-m-qX^22rBV_90Wd;Zt^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_X(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
