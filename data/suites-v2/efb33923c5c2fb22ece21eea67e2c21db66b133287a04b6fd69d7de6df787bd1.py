
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import intersperse as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FbPm3Hy6z|N=OwT&IlgR|xkKl@zncQ{=1Yrq;klS9uK*&MJ#Y@(chXo<z5)l0W-aO<OatJ{QdR7cc6cr7Afc6W-_<y^K{{8w_^{RV1tAW(Ms(P>L)%#!7^Zb)6%ii30-aG!YI{u#(c?DgphWq94plpU^vr#tXL@_F7OZ>wU<*@7?4gd`S<@MDzs*#{s4H6SEd2tGJj-w3Z<FeVp>{f*$XK`~yU%4IQEIAgM0OI1K`f6_X&2o5}Y8>8Jx}6~GRi3$ctrE8D9?t3rJt(3FnQmY#uO?I!V`z$$6NrLR7y{}8>P5RlC0?9VHMUVR=vRj*PFL#kdhA1cGeA2L`Ia_4kfR$w#@VOXZcy>KQkFdmWi+giQ)l1Ov&TkgF+Wn~M=@kD&pokIjd{ZlI3{*gvlw(0fl5U;Wq3nX@6a|C;`bH5AK_<UE~^jc&`opWkhi6KQeO;Cu%jo~X%OL-EkeeZz#bvO)#iFe$uYw`VH=@qibc@*&=mh1|2w4EQx4{#-Dr0Tld^*7RJM#(Fzn*na(7yH%BDT^R%AQl$abg@?Mh_#qDeN6AMJL6MES+v<q;VV|0uie?7tmDUitH~IR}-WtB^gk03^yBs&z11)7p3tij$Fuf~8&XAfh_tnA(Oed`;BaO8f9033KrjyCB;I?JgGB#VWgz44IXJz{q4aQ55oo1lJg0C%Rf{4dSV>k^EGIuz@p`DlYyy)_Cz}sdkED2?KD@-a6bC(>H|M^FTQdyz>z=StWV(n4Yop2F5N#%LMq&ii!VrgujNJj@3?s!i?u6*;p3PXgde0^PxqxM)6V|ZXbC2K;8$%enr-JkfE}*s|N|Jo)*s8KA>^5S96qFWD=zoT_MAY7g^ehc`BL-b#w`{muzy&fGNhyn7wS1&kduavaewFifw)=lVD-uB{`R|8bu#u{g_r=gVAUK_R&?|f<j$yB{lzM`X2xfvTu)V)@pfTU3DeSS(#-MC_!dv%_md}C22V;m2v>&15g}*>;SaDGji7&{>0qX*`Ey0q6}GAQifBNVNjd)0Vzehx~Hn{DNv@mSL|iHa0FiFCaz-ks!bm7(a*%kS<Ut%a>{6paQABJF~T^N5>)9^?A5H9L7R@O(04{d-!;r$i^Sq~qMIPHc+KRPy$+P?z`Gu;7DT6ICedjb;jimBWyw-=oIRQ71R2(7nNx5%ip?qTyTBJ*wL!n5O$F6PqQ(d!r{&qae{2J}rxZP<?I|Zyp=hrMPisAR11L9uccV>8ecgTC=%f^lQsN=IODR~ONlIBcvZx^CsM(Us#+N4B7<>2CAtU50andzP;3Xi&r`8g9-K*Lx6R(|tVg|AqXlGbphE-<KF<FpVZkNNL7}0_U41KoHbK!y1y(|<LfW?}v#4p~dy2Xp~rtR)KXMr-R7VywbKslf}AW}>L9U8OmWoaK}ylt++CITfcTeXUESapq<ovhmQCEaVkOZ^t&jiarb(*-j3$?Gh6g=@bp6~CjLbj|x+q0U)xsmEN(L?@`-zi_+k=3nxfx2EOz@`aXjgxMpI9f9@;3j}y^cwC}s4v&_oI)ukwWel}<8|P3TR9&MoZRRak-g1S40=Ox}(Xnq<Q0=1ZCT?N&RyC%PN6BkzP`|f<a$Cn_HNFbmly2%d#86nv`(tyIi7nrH1cX_8%MWr~VEIbXUS+@3D*Fyl?f?%^m;8(LdGh=#2cZY-K*dIi^f`<v5-Dx<I`ICNJo%x_g6+*Fj*CyhA~|-o=^2nsK^xq4=YV+lk5ml7?8jMX;mJ@BKd;?NJH>X<9WP?R`_VwUsh6az8Zo|xOrYP`iCIU(T0JX_`iU=sd^y{Q$5NR&@I}7k6D9eMZ@tFH@h?~$-IcZVFh*91ZrKvWPV6?mgp8p`#wJQ8zVh=;qF3q8i(20uYk`+~8AYpE#VAEWW&);%5pThheDG$;Cqahu91s)01dxRIB&)fy8pL!p4XieTP?~Q+c!*z}2E_@!T9G!Dx(xBvQdeO7mK(&2C%>&UKhjb+nut{+JemupdsVaI!Gnh!#WOx41gED}wVu?f0QibPF$V7hK}wEa446-o9}3*JTleg?joG`PxC^qoI=cXr%dFv3R%7{8JCu6yW3j7a?cZ8?chzqX*0%)1qsO}EJQI(eD>M;EGfC0_7}UnnHN%_LG<>%8#+*Z2^m`VKV(RUz`jVWi-UISIP}~DW03{yr4BztGFaq2M-hCk7*V)(}cp58x7%E7m55^M>5w!@P60IR*@@AcxV-JAxK*u667Ef_4H1y`h_|Q0H%EV$;T>z=E`V<!oH}-kid<KYP9UNg{Sl1&UKLW)gPz2B-<h=N`WEy)F_#Wyx|Dx*FF5t{VU)EQ15?nVaBgOhc|G&%3#7pHSZaq-)+$Lw0J(X^%a0*gAudnR|4yDw{{Fd$-<oo#Slenp6T%*wxGnVyh9K}CM43Yw^*ZPTLs*p^17O(DsXMJ5ZUjdp3)L6Px6xRJC5sHmUx;P6hyNSoZd#qy<8S7l4ywDQm2`HX`?1|1U0Oc~P=L+gTMDSXQaVXD#_Y8Oev==TOL>Lz|7)|`*-+}#9nBi=!kudO<U2h}Q$d6_7Js^%v0R0f!UKks{sebF{_4QLD(?3U+Y=wyCpZ-n+N(3DLXc8=$ys7=N{^EfjW3}gNl&raoUHljIV)XI')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_intersperse(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
