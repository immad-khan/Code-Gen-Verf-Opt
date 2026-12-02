
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_spaces as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJTTdiK6h?t%XJEO*?r;f(T$BYz6m{Lm1IRAI!;G4&5@U>Mb_$p{GmX`aENy%-F)=YQF)_v$6W@$~$^9q&<f-cJ>Qh}+-81Wkoq@WXs&o0i^L0Oe*4Nj!(f|A<_zEU!H>B>gDQSA-k#p_3jo@zWX6>zQJ_uh;4?d!aL%HXeIBnvPkC}VUoOYYC;O;RjbK3j^{-+ai&z)n^a=)eIz-=@;=U@Vs@d5aXhLV;4_OU_uk{c(LjfDRTh_)Mk!9Q~Mtma;1Vcp`R)sE(JY{%la&CX!7ZOk@57I|BWyegAmDseR#LaW1(Bid@Yr4yI68f7+u!?yC|0$he4hxpX<OJ^=CwXa%!^Rh+D-lg-DdevZqFG>Qy9k4Eyb{9VCP$C9Pr_{fuv_q)#^rCd_vPLx^FbigsdH6eBA??i9;u9icUdi!^e?d#M17?<z$;1|)=GTiC$N*HHBp3FbQ&`k#l;R7s2^@`kbvHSu*(v$pHGE%Q`PE>q?xu&Rb8`3UK4~|f5%(-Mz9mlED#LN*4!v$QJ3N@L?Smm$2cP*XrQIngg=}>PE3zo;MJ_FjiUQyzC2Am;6@TN(6613H46Hobi?@)IZMMwu5NyijVlq>lVwrySlsucH7g*CSkTr(y6Ap@^U=^IJ@dN_<2?nN94D4$lfVdZCM;uxWwz|tuv|8S=A8MK{q8o;H_^lI!RM`@~{iXzP9#CS(b`ZFWkfVYBb^;Ri3ckQ7Plf~+3FdJ05w5VQ0nP(#4V#&Y3)98CyNpWG%_rV6-+x}__zXs(ZP8zH#he9`O~BHE6_rhdpWzrk0ymWmZgjMS13tZ=Y!jz)fVTklI`({3!IZgwG=g0t(z@#^DIQ00l);JFY=AQ!q@}>##BRLowAl`JVoWvcMGacF?8zM^2#)ZL22=2B=E@Y+3M7#|P=d%I#2(`F*Rr7WjGVb)LZoqNN*N;XY!{z4j8Yc!lA4*ckCP)K18#Bd>y-k-p%|!aPe}$;!Uy<z?+Do0%iYoi-;cN1kx<+rgE3LSNcqgiHJU4T-i?kf^?K#qWZ(a}b2yar@DDSro7mtz;}}PH0&)%nid$hN8M1f7N}3Xqkp+u5>>SKSWf0zqNRZVOu@Q4da@#catCAn^oGl5Hkp~<M(yM#vn5Cr-`4sdJ@Z2Z(PWSVgWJFRDl+~g(sjg2kuZxQe3yB~+E*2XWt};a_90algZ$HJ}u50YmFw)O`BmEfHW`(Pt0zen8KCW?diAO-Gv(Isf--<@r7ucCCd+MCFmb~r!<mo%)IS(X>8d`r|EBsO;+(Mb~0=+WqcO0L6g~L@AsTbwX92~MkEo7%TS+gUdZVcvWL6VD+vZ&rKt5cWtV{PJeiAx&mLlEGC;(*;wN}QeJVPLgtOsq|Xag{UK*Eq!G$ORFm(e%EGo9ihd?By}Sp@|XpUYHW3c0C|SyRP8JDQ+cCy$%Ztu}U9{cj^k<r@R6o%HJq*h!+9#6iHCKVOMxy&=WH18jtmR)MGbFzG5z?>^mi2ya|Zj#=gfndAl2ur=k`muT_Khx~2Q<&Q#y@bgr8m{IKVP-R#NZZuWi2w43+BWB`WF*$+5qBPUoqPM_qc$8ZQtihlniwlI_F_i?jd)|$Po(}x56zU(KHfKQ}jFoWth6^1ERlUG4y@h<3RY^$<QYyy0q=b%V(k7pGN`$dtrnSOz|Hv1?~BtL=<Fm?%rTusmY@FR`j0D$hHXI%IEitn~$P~CB*MM7`csIT#o6m}f$zQFr$7>>j7Ls{L0%J^OB=Mi<WKk${_$Q38@j5J3(g(^kgBu{%(q~z7t1r}ZZS+TCig{{73=;A3w7i_6_UZG$!u1%?yinkko;vCGX=!&WjK(?TRES|%qHk@FMBkeD2citxbLAwO6cBB4bp+S-LA_0NL4m1+$RTZK~=IDJ~4N+0@mZE0nqF_$)jiV9H0wNr3HoqRa7VyTkGJBIcTG-#}>kM8m|0oQKY2*Sw3WoD4fhd!Q{{i<JUlR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_spaces(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
