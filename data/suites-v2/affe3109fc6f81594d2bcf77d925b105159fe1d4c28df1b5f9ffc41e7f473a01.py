
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import min_product_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#rO^6&t6t3x+>Digtb!B%!&`r`yBD)i_(X81ZF>1_V5fdZ?55Y)KFyP3dp)Yz63=+hHLc|~<h#S<4f_U&CD3X%|PlDnl9)hP7c+5c%f9h4$bY6AWUr$%h&SB=G>Q(itSFgT$@AX_y2_b{#^#=Pn(*hjPi2cwG$0^6LXa^ZOB`}E6F8fNMb7M3^Q}p(rcR}D;5Q+qD1LmDO@hJJ+K6LC8&jq1$T3~2TXM_wirJw_SLG#?B$7Tt=aB(Nc$4?M?^~Y7fr27bKfA<X81VNHqKDE)wkA;qOQ9N-`hxu1-RLWP>wqX91f7XBOlkO7uU%-jL{{UVpjB24dr6pmaRPGU&CY3VH(Ux$*Y=$=K6*HuBBTKT`{)Xqu8TjC(+}ekKFo|ro9@?Y6z<0owtccmx03Q)}1Mo?Kp8@%KfnSF9*93kO@H+y30C-E_F93fd@DG5m!32l!x}+xaqYfsyk9E*X4UTUCJ{@uVJ^P_aljDo*hu#$U1Y0-#y2bHA8?<V3{5#;IF~^_9;Q1YnH`x#UnSBkDrwW?zNqH~B-}YfGvmC$8RHWzc;`sDEF!L^sS9UXe=Q78C?Pd7JevYrLfmVk&{_rrv7aryK#baR44UQjr5>~{N7=p_e{Q0Mk9;W2-`m2NJPww?;|LGPH@a)#Ph>Y4-etWhl+mAecyiGR2SqQnb<Ky-I*+$-n=+;{eru|G4@QwFdOtZUVz{!;kJ8#Qfz|VcvBb2O9bNTOP2tSzO>^*V+$+?2Ara7%+W2;Z6_o7pw^=T}l`nS-koYk<!?H2UX7;BknuWA`r+z&j~yf-E*xc$pyg#dbI?K-`s1%X~A$EGW2{}aH8z)P8BU&5Bfd~4%&Gtc+8k(cmTm7`j2zix!w=}y3%cCmpxL-<bOyFL(jFW~zGh7d#EL+L8u{Q@5Vye9C2fDa11KH5dy-9yh!aF1{A>rK3`j<t`yUM!=oy(@ZuDY^DQ>$Ur_|IO#?$C{h3GP}x{*BP;58C~?+vY#=m&lUGg?7rK4?zs{=W$ikhB**5NoCj9pvO3!Ck*!U8V6}T#zM)^b`DT>kfQDdNd#v=pj^|&o-ica^VHx#C>rR^CuKwC6#QCAv{cuCic6iQgthx*R@t7}&P4Kf+M(mGgpPp{L;cOLIJXYtWf#Zd7xW&pRxLxHI%$_Q@AU=WM4DktP*_=M(u#=0ax|2CO**v=QvORe*o>R?{d*hwrDknFSQBSVS13hvI6osH`I>g-{*h5UQq=6--s-JpOWM+-Pq&-VTU;{@jF|IhLYkpjHl%BI2aJ~|#tNwAP^oW8hWr7@@AIyC|pFO={^=dP7>TKx8Z}b52-XPfzmQlSI^L9u}md#P56>!A?vslfQ1xNkeBa*Ik{!OfBtr(QZQs81iJhEqbwQzI$SBvtDuZy!M7hh`Q$Zfe72gZEA#t6nEij|z3kW%?l9W|MmoQ$exoYSXlL~D+24JRcXRdRJFWk^2RQ^-GY<=a`G*HybKRr~$x=w)LLYn(CVf2IP}#~hV{tX-FbNo`G)Yah-j`R2^<UdifRSVr}<5>cIZjZJ0?2W#LTXGT4QY{_P;%KjNyEM~EWk3Vxycq|TgU+C-JQH{~w@O5neY5VD@`@IfsznxDe#k;cheB1Eu8P!;;M7@Qv_BTvn?!1Aca%`_*zaiSynp3j4P^`kbdD+F$=ss2}0iM~vI$MpkkWURUUp9|=p36qk_IgP-EK_UQ8Ox|l-7PY8@T|s_;b?M+30AgZ`_n7%z9~m~uNb4$;HA9@@2qQ=9skQQ#ZS4IK+S0btkEkj@qJqwphlp5Gca)cmn5>>5xnS@w^-fpfAl##tY;Dx1dp?+`HvIM$4X{>6RJ#S^K1X*P{-4;Os?+mKYgj|mj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_min_product_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
