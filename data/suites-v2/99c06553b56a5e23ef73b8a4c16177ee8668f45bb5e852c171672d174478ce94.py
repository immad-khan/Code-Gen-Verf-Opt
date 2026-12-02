
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import add_pairwise as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SCdx%t37@xhbnQ>=*?Ao#}MNt_JYY*22iPE_eg-}RRf<y!fISu_`-IS!rgi1=v9%8;CqQvqaF%tSC>5lYAgc-Y*xGA)&s}55uD!Z+l+HU8ZZ_eYMbMBctJAa(Ld(S!Fch2|xecwI(Vk(u&+ozlGAGeDCR9!rz@sPp8G(6>0J^Y-*!wfvMqTvy~(L#R$yeA;Lvv_DG8{x%tJj}ww?C3@t?{V<Zf(Ohc$iPOzaV8$x@X#LF7!Z!+JpWBjPF4vC8#a>V=;b6VY7sX&l@$367AgzLZzQbj-i3cHe&yIN_%~e0+r>5HcOfjoa>p;it5#n){21mz?mCRmFb6-KMNjAq_$bxuc%IyFZuIc@+!abW=-~g27pfD4K#gy!Uwas&Cm9df8%l70D(DjFH-SLAVtMBLpp%M^$|Gbv+kJLvB0$QxATY31235Q$=vD_L4b5A&(bLTeyWQ9+M#6&g*l;#4O5Gr9LWRxc-TFcwFEH5%ESN14^1&Q>81jTJfDIBP&I~eYm0n%#a5cI0)Kq)893~S2H~(aU04JI4*B&~2K@G(298kjy@q!La<(U4+A{#`Jqc6BICGk@B23c;ryK4Lvw4hU!6XXqAO2bL5cv*s`^C0s!u9RH7MYV$V1SU~yf*>QE)8i&p8bR}=Yj}}*;*5?M305-2v`i7lvC?HdSqLUZD|LW#J;OBVSyebCgbY+wI4r+K&^(Z|^_uU{X&&U5Q!iXu+0$h`{`rkCiD4ppgyo}QqCCQ-sR~k-sBAu$LshCZg0@jT%vBBQNjDZZxPH8b0!VFYrmypVrhF#vc>f<O6uZf)-$MSN$XkflTIYgzT^cv|mCeNmk<23DE*kUXl-s80LruAzJ~@b*a^cY6zuH5WuHy3!8xHN5w22^3yvn3RVsd;kM;%S?{VLf^rGJ52UNN`XkBST;6-%5FlXP)-r#1NX$2a+s6gS;hF8z&nc60uN1(mJf)$c65<H`GbhU$3rN89GCTIh|0#Xs+SsP*pdA(L0z9FqVru>jmg&<VI9T(gZClMNC05`G(5?p982+p^=x;`4>d!|hvseDt<@Y4O{g?_N4#oe7H@w*LOz%UNSuG{$0uIOn2^#R?Y|odx-jRLjAD1ur5vAgj$^7vqvxMowZwc=*GZ$(RCUEjU1;U#|+s6rq@GY)xRILK32^5dZ@Uu7i?=j9;G^P)x#hs>VUrBs301Bz80o@PKK_0W;$Z&J^`Ha66m3T~veFMuScVwXJ++N|7g5uHHa%64DbwdK)!l5$OqW{a?I@*UFj-q8^A4qq6}?=pr=JKhrh~LGhVc-G!nybBR~Ot?RZ|j)%p=d!KnN%-dx(Y1c5qOrPzNaxnMWyv4(&Y!jq2!Lzj;kbVS_VkBiJlcG?IC6r_Y^7g-X``J^$l`s*egeg*!eKL4gusxeDo4}<~levl5F)ogY3lJaWDzLzAYjt;|$Kl07Z3?n9c$@T!bTHP8iv<+Rf{9M_Y0|5ygZ{h#cc|(^z%1<Hjjy=+pS(kHncJXCZA>aOqlI8|B9~);KrNfp?TVx3r<uI*gX5=v-8&DVhh?|^F!|QHSwfAaxTOlbrK-zRF*6)&tdq?^cH;f#mabl3)dSg0pYB`x)fY`=BMGS6HQS?>o#EIvUgx!%I!8@OtL})kr;`V8h~i%2C{8ZM8BHyf^PKKAl+$SyUY79=xrqVqbea~$B53j?BIsy7$Rx&+=|*6rw$B0-)085dOzE>+qtKEJgn`^OlWI+y*P2rHnnI=SY8);>f!+i+jC6o&3HhRskVmP^B*3k`mm}TFP)*0)(A+qu7gKyerMGQu=ez?*VyrM!Md#@_{Jf}T_DLkVi3Nuj?OBXM=IY+e%IU{48X0;#8)yp<m!vC@VN4YwCn3;^E-EQW=t!!T;N;MhOX<6j@x2F6$d;xCgt6XcqBqvtJ&;@qYH!aN))+fOPf-`vCVEy}ePZD(;UT`cD3nObT};g@>VYXvGf@|-vT6C-eK)_-RIaQVc%k&ug7IWs47WIc$pf2HAGVZ>^Iku+apk=i6SXtUpAZ->q4VZX2*dkMUg_P4wD^5>{ey=FMhg-fQ|nR$--aHhivEmW{*;Pc*IAZxb)s5fPj1H8(KiQB+61?$m$a8}PG3KN<dWE>>h0_5o4>3-X)pBDQ{U`<X~SruUZ@k-&_mH&ZQ;d!q>$lHE*1SqAtN6ghJ?>XF5Qi)h!f(JR~=%XaY<f1%fgREWK%kaUyxE_07sq+v>uVsXZzT*J9a(&PeG49o39@{`q%->FaDMN?D;icUNfRk=}d4Eo1Y{Kx3WnQ2M8dO0CpI@9qPYu3hfwromiYbPGjqc*!DFdHYDRXu%`c%VE)3%ZIEWz`ky*=b#`OC+^Mi=B%d)8M641dw&Id|&P}{=rYWW=hK@<f6-&`*L5O&2b*Kc4{WdS})aLO2qr_Gw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_add_pairwise(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
