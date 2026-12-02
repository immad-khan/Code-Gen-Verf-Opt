
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import volume_cone as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@sdpOkT9-l^<!pc3jRBkh@GUEs-<{fF|l8rOMxKvjAqjqZ?6N^3SSW1~yo9?LC=%Ti4gRGW`Qwg<BcEo10xkMLXH#2g{`Pt{`eSgoH_x%2N=leYGXTJCE=led{MWfN|)Sl4EpBL)0hZcDd?rY`YlHx?b|8S)-dn}y2T5!})<d}03UFpvry0cd<r~GB5rq%F@p#Ak}0phd2zNLVu8Xost6(B^A)2C*?Ie>W3GW+QPqLW!)68gyXe<5Zcw9o;ukNv`0aXAt~;s@2pqm@B|7u%nzN?X~@gZ~a&C2dTq{gX?4Eo&-TS7`(Y|0Y>^vza9_Fm-A4(FRK!Kpd(cV?`cX0tnx`At$SUks!#dj<b@l0FhjK*3|L0Xh5uLO?mihbqX?c#atM>`nOy_EW7@XxNmjEfH2$VI5i--!BaH^g~>Z#Zch%(1FBkJ?#A5CoEYT$W3<4~Vru4QY+De6w49gPXvAkx-95p~^Xs}oaTi7e4K>BsG*oY5Vp0c%Ev6UOPNvOpAq2+CaWyu#ve*U)*E~B1zikOfi}te2du>as0TSls8)wCq9mZrA)+oZ;)jHyh6UN=BslpD;fG+`|HO<{~6dc7ste2R5yrowM5T50E9)U~;OpTmHX&v8P&;UeNv2Tk=>5CwhhdUGsJ6nK+wtj_YyZ3RRnwPGL`$=tm(_CWvR^zun$QcM?*)tj@X`12^Nk$tVUy{G$5}%Z12c|tYM3B3JjK5W^NTmclko|k8Q->o@6#_dy^!1`Xaf=Bi=y$1}sbQ7+WJI5EE_v@{BgpnwRg5z?7ErXr>hN>TyWEg31B;6vT9;Z-CLq*k{+p<vbOd>RJ*qT}p+*^0v7FX<x??p^tu$;uZh_bBKh6$d+8YjakiyJ_*(>C!rVd6VPx71Ws9<BX(7&IXVOgRMi1~Mvp&uEoLt08(cS{mj@42YGCj$z#)HLmpmd=ooB2K?Pr2x7)l@jw$V=$G5H1#~ZwXjY{3j={1m%gUk_?a!m5cCCR_mC5};fl}$(+oRHQdo@Lq@mTi^8}1kW1eb_;7s383|l*w{)FM%`rY#w?e2zT>Xbutk$MnNZ3Za(l=gE`V<ZnjpqI4$V{4{oNTLx1MCjDS?L!dg!toyt&I!3i3L_sK<LiuiV8|n~HsZ~I`v{lF)Xck=_3RxYkJ@`}SD$w3QhGOF*Ra9+@^EA*P#np*n?v3};l)s0;ESAS1cB9qLeRGl`}`FIf(R^}rnd^n(!d-BX?~pRS+y5I+;g0>>SC8u+M9m+@P?=Y3QH+Ai+>ijs8Qx9S!VD}+1}-tO(G=zv;W7t<|OY%F#W204`Q+lBWjRtF_sS|Vy02PlcoQv_cK7mG|+N=rteS+@U(3Fb19kk-z6y>Gd@vd$*T+soL8?w1!x-<Nmle3QCcciE#JAJA{gU~QSbI0D;r71bhEi!U}l^ERBHssQlEE!b8CYag1|q+9pLMzSI-k%#Ox!;-q8a3zr$T9>@6FNGxFJ_N6D^T;ujjDfxbwKQlc>!@D-I*BQNfi>xm381%Qj`i*kP2#*iKap_k39|1n`9rPAu^t@-ivzhfY<cX=_Q)9iRQX4Ifi*zawpp2$ZKxom&%3~Q7!0V{5mG(M61$yH?rxQ|La^g?bnu`mT_XRBEy^T)Wvxc#C<xiu8twJ5PxUTA(sF(mn=+bVpX92tV642zX!k<t9RfHDES541aKlk_P4VtjiSeO=gk1TnP&?5Qy(AOs%DCFZtd<FqIhS?#_@5agCgebK}TC6_pG;E4U(TLysGA6FKaQouxz5oORLVWTNPg7>04W=;uZ0=ACWr=GJ^a8ZJ$PYx{}bJIqU7QT)ZVZ)&;o5t{SJA!TJ@KnhI?&;Qk-=d)i9}G3a=-0&U>E7zVL6APpO)=x9EPyD2^Ysc=LUIwt7dTMY9O~biOcY}nbB|bg?bAw9kR4=t@n2CG6V3*t&gIv#E0paFo@%9SyV>WDRgqe}E*we^?q7>}ONr$b?$gI6xWv;9w)ZDkM*sI&LGq#(N2B8Cdl#N+@9Jm?9y06LBsM>Dhn<5nG$arZ+Y*<%1>YV)T_%0$Z6<YM0JNZ!S*-lcQ!-5PVNH(om5Lt>g&;^~@$k8f<7$-A^7z%#&*t4qOprbPH)VC<<Q7ZvaoH2I%m(u?g0vkU8$G{p?^4W0g)f0NpWO5s^F$1BL81Ts9j{l_Cy*BSXIQ@+Z4>61vIe9DQZei$X<6g<o$?gSlP0?-thm0J28eR?n53FWfDFOrg6r~ST<1b312JYr!7keo#&-2Pn~h<}$HJDBqHoBEwxo1$at&W%h628Nw4~>Emq#zf>}B|jSP);aG1yRmAaR%F|C({p282yP&sFJqlEI>@HcwAlZbXpu>zSt=ZjMt7-S6^xJ%7d!Qvk?qIbHue&_vV3v@;YQEB|O779QcLcHIZR2SnfL6)wB_IpF^nh3~cq')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_volume_cone(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
