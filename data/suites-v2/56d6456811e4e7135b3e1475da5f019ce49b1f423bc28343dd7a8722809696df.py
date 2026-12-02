
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_kth_element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?TJ$BnL3|1q{)lcH2X@|zi>&w=5?c6z+&=orQx;cSv(U5)u4C(_2N?s6)0zeSNzw-XCs;b}h`_0FnvHbwkrw?!nk5dG70K2f(gkR14_7v8}&-6%Z5$_E4^NY86hljwU3d=1K)e7Yl$-5a$VXrBQ*h%C7#(QGgn&Na4^Z^V3+zMopI4n;Q>kxj0ZKkgQJchL|;a3F5@EBg4=tZQ6yN&}rMi7O4AiPJS1q?_MR(+x|QuDY|-a2{gi3dP=yR?#vJ7-kJ-wDdpN^TTn+F?)X{uaQG0DcAVCxE|XeGMt}djRnYo&$Kf<kp*KMpkf`*TybSE6JQ%I+kcjB7<{D{OPBpd<J`UfcDiQ+p5hjuT4OfJ!>j7vOdRI6+7$*tLP$IK&DYRJu|Fbc&6gr<Tq!3c#?PdGUKOy!+46{sCw&x&TF9aJlR(JO76=^w&A9Wo!oiTyJ{JOm77L9BsYC85z!q{j+J+qH8`p%9FWmoYLrV7LL-l<B@UpGL=XI{lNtedGI~2*_=L`twF1?<UbSs_FXUY&SxJOoEopefZ78uD_SIoV(Vg9-)lQQfg!GV}MxvBhP~ua`+eO`&9!)y4M?px#wU0qQ-p~tJH<q5J-+CI8fjrH#W^-J@0u*`ETAh0lh8u~eWZjju3G(DTSxI)@0pQ5afXvL3wFHhlX;J{2W6%J3Q4zwXJ*;N{a@JAW3$tuUxhOSDJmPx?P}!@VW=rz~3e`cKT&^rrqsdglWnDI|>Bj0Ta!Fo{M?!gV*>T#@(s6n_TILymF4VSM+UCO6O=M656xA^t8~RnWW|T<Ck$=nRpPr(GL0%I!qn?C7n#j{`?VMsMU)%wdbRwKf8Bd~sPQ+oagaSJejl%TO)~PhRrfGc)if2V6oo80mR+*@d&I%@4=SMn{t~MtZnN`)Oo<xa#7H?g)XiQ0zY@zmgpooByTQyxGM_XCq6LMP9<;k2i-4T%6H65T>mydQ**GCK4nU9_{jX3g=Nt@3{5e!ZtP(E@pkXCAU$28+j3m|~EZd!CZgLTs)Tbs5b9ooz@klI8&BO4<(j!A<F@Jye#J1V<-G|51{+masGB9dvDh6f^U2ZXsseZJWa)GDvk4!l*CEau(cKP1^zYRkS_Mm5C1sx8awGByk+g?83N;kM989bG~T@?oMh$Be^CalLGDYgz~5V#PPU8&t=0Sjdk`i)X}%zwk#x+u=0Yt<$-EwT!Q}5iD&;&Aq)`qfzDAh7LXo+UuTV8>E)X$2NpF9yF%K{6GeEB%ZyAy!?NJB!g-t{DykpQAyP#Il9AT-bB6gf%L!wZ8X7O=7^#$vahP#x47es?5tH#r$Cv+(`6{Wv?ccql`r@8OIq6hpxM_e0cRn4P84_7V3nW0G;-I*LXl@pxRr+yo{p%~<PugO(k0xOW$)x$lZfh(i}{(8B}dL<zm6f$&YUKL4ZS`0YEH6}-d-AOX4bs???Jw~7fm)tZ(mGH`^Odju$cUNPEBu@T^=WPZyIst9Iykze=v72k*`vh?<yq@7u4nD-mlIfS9-t6?|Qvz544TAWP8;++H0jaQ~;h2<zS_8DbdbLR;ElRZ!#cBfWMv{<Az=+J$QL16Tphm!2$2j0DaC*^u?dT`&G1Czb}Qyckj%QzhM3cc)+ZQ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_kth_element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
