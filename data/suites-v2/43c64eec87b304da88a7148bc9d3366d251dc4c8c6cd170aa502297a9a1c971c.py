
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import substract_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FaUyBq+5TDuEz1^rGhZl&%Q-n(}8x_UV74nj|BP1Z4FD93SK*B*z7Ee}0!HAG=kdTn4Jo)4Y$e(YJoEM@Hd=h+6!7S=iUX$HySI_KJcUARN&+0wQZP!#+ch{d^RrTCEmn2CyyVrn!!yS`<!=`z(EWywRK-g^w9rJrU`P=ws@>nUS?lhcc)-bb#J?8fj^Oy$$OxU=~Ol_N~bB6OJAPitt*vl@<@!w>^z=#<vOdivzji+X<Wd8l`jm-W$@ZFh}c0qsZlRYar{n-7h!yVm59|m7OoBuTF8<}>hCvW`9RNlkR=gX}|PJi|F<JSfW{JeGXn~fi`T;7vQuN^*?fxO4(j`qGykvyZi@%7(M|GC!Mgh7)04ukw%F?1NajRB}Rb<Y~$54{_jH-m1REN9PXUrUUvQXzU9-1^|;>MCo4jMp`ys#su?<wI#=hAzqw-Hy^l8EE5nX}#J~kR5V0rAfKHRk>|Y))JPL@#n!u)3C_qtU7im!eU$lnRV(Kk_^Ut5?yo+yGVo~`~Ob7V)63&-mMQ?n=#JD(3xG4pvyN{CoU0Ia*Ghj7;{656f6)cx6d2-u++~Veb#>?tGN{NMs6u1f8W8c-h0#uEajLDd6Q#7I~;M=^%x<<z~1A{Yi}MpOYN-=U}E*Yd7WOcVpXWTPz#kic*D)gxmZjjw}%}u03w;H0b1gf-}K=k4Ix|82Zk^=Dqy4&5ywV|R@1Q!{p8}W@9vDQBb;}o4>B$gLOt;fbNm#a!X0pWBH0=zZVijN(0HIKG#s6@(8NlU;iJ}{$OVgguz1;9FJx1Wrcw-KDb{NW-n-cT`_hkTJotxM>Zk~L(~GeioVQm-Yh`#?@W~ZrD@?g^C^{dBE|<$fO~h0m06lrB3y|oSx?Tk32`F5rfzUhWo&L;88B$u*F@@1M47CatNxU)@=3*kbD-x$?)$vij(k<wkMvAMr8N_!=U8P?z^x0b<Kcg{aADbQB$(dY(aD^Y!WrdsY@j<?u+!mW~7eSo?=iUVCX%Y>yNKVGUdNHWsNi^HmyBcu(2Q*1=#j!kKm<<TV?$vDJ;C~*KCiM_fX<8)ieEr3ZcA$<D8lB2mC|w+4JGp==Yp2oitThs>wM{b<9AFvpB6nBkU?VxkLWz#K14i>J+K>^~m5Eu>%s8>Dx85TyNL0gF%{F71Lo>^BE^{gx?^KJx8b)>3HHzxGY%J2Q>x4ZZz$RCjp#}3u6X_ZNAs~nGu35?A`ukF0rKfN~Uf%rJv8qHW^rB#qEHfAFY&bz#G@MCB-uTUltraL~KNww^&=9;8bP&Qd>7lKSaETjcksV))?5aEgsOG{yzG_h>>y+wkI5OXm7|m?^XT{SrEOj-5&<CkMlp4*jhY{bc0-IE=56W8;{wk){oM0-OF`N?`&dwoI>@M!0wqt4;!)2<or)in$Sx9y#>dTSbigs=63y|s6%@Ils)vXZ}anIJjU;TIuMRBMhB^M?2+gCpe&GZp~mX_orz%NWKBG#n>tk_$S<ud<!^{TC*Y;zsRLv+EGE`c!<%kN!bFH8M`B2dJd!6`9oA#>1Fs9_0%6q>u`yHdpW4CynV)Q=<8PCo-quc+Kk{AMy(oBW4|w|R1{j{{P}5;o$tuzB1nTBx>0{G+_DORk)HCu#asW*{Np+@Rzx+El-kGAbOmO_wSgBUKy2D$tKPT?LGF-SUIHa-vo9B<7ZAxY;85<+u0#)lebn7769qkn|@8-kJe8k}e|E+!gf($w~whR9FG!)ss9$p+*JHywClB5DsvL&URnA`j9KwB4^#?Rro&<+>hq')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_substract_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
