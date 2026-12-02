
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import min_of_three as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$_4NR3)82;`qgkFeCh^)*ZF~OfHB{_ykd>^cgvXM(DS5ZX8$8G574JDiyIQp46Vq`zND+6?8QW!reQF5;eBv&QWauiI+YS+7<Y!os?==;9QIp>9Qx`U0w-968F|DNZ4&!IO@lB8wkUbFVcW6_r|ebIg;@Y9xcWN)6nSoI}T-wQx{wvoxnN!y^dcrI%TSnxR|#VXlK$|5A2vty+MLHL~HvahvGcG}l^CbR{D(Vkl}enw^0`@v6{`Vgc*2#*_gOl^0Q1EVs8BAoZzl4xb>fS+>;H(!A;Y_D)pX49$LMmT%jGK7os(igZD@5$5m7T}zXblKiQ?EBi*)6eZ+<B|orMEI^v1(X;1J1q)C@;GFM<r0PCHNr8-FgRK~lOvD*webmJeAvgeS~?q!G~9Aw{t?5AI_k&FD6bWm%a-lgJ>Tu_ka@!p%kjYSy6gXIs0oAVD-QcwX<gDe@JKM#jiScXy^ye~z^cG%X{Nq3drUwy_W0RwqH&zS<20F)0GM9y!MLVR`>S&6Cs1uk@gUJR?!wm1$FFWPDUdXq+KxLw!MIl+9C)LsSSv@Iy>}$P&R=m;zbS$|SlL+p?i1FpD(t{dpJo1o>avc*>3v+e@WipPpgD-QRNfv5Uq8@RA21lc-rori&8E(NPIwsGgJ;uEF1_@($X*)4+4M=~6`o1&mkq*N@S1y6R11~V!X4V2Xw7=rBSSj2_ipF%9euytgkmQh1dj>*#wP!s{e4sn3jj7@98tuK_;lP87}t~H`MPn#zYevirTF#$Ga6X%6wZT0!w%4%c$&|*TXysIvM??MqI2UO*YaquxjvrOY(bjKmS*<7K4=X#;CZ~qW}Oaz9PS*Ob-8#iS>MymdFS?ve0@>tu^!CBxbEEijZyo~istbaVJ}3M?XSJ#?QvAMd?Ei-oH?c?GSr@x0fZW#-V}OI7hoKnzr-E$yA8)jys-F4#PAC57mYZz?cDl=yF<oh*p6{y{X;kMGF%APua<1tQ*d2|9hd`y8iNCapPfPtHB_ffv=_Fc+LrJ*KgHeKP+YXpBB6P-OIVBaV^>aoTr()Ejh7s&Tt~E+$}p}hzGe98;yI%E@jCX)&sCB&yov2~9sTu|(u;0cjkSNZCMwAvaj+ZVy!WypW<%q9_#EdeZf<BnIrhc5V7@9ajx(c@;R}@*NAH;S%;uwJH|~SIT%WNw;d?kQV}2&n`S}61|KrHvkKpoY(R;&=aa=lTMpf6J6~TcDe29G+BZ9p@_u&{z>6|dMRwdG!nrlxwcOk&TL<cq4zHY;ti(%t{kRv|EPb5)~lcuB14hMbr?#_9yz26%5mkfvap44W+!3B~jAuvc$)#TC@&wMlKfX^{5J-TLYQqj#$)#O@MeQ0$!x(n(sF6$Z;r#)$Q((q}A!Iwh6v`@&T01dupf%k)UM>fsm&T~U2P+#B(?+cANHt(7-$A$!t>qEuRVGFh~djC-TrmA6CO?=>;%7A*Uo<!8}tq?~wPjRi7Z~FY<?{p`&cgEiO(r<S<WO{kBxpM;BqgNnp3St=AFpkp&9oo==an`8AyK>G4D!h>3l(4rb-&D6QasL>#JtNdAp_aW{x-gE+O!j{cNfx?!zVTZ=H1e&~{4YWjIFEBAz2x3o+gNV7cdk?YBO{}FXu{-#AFw_84x*1-n&U;^+>=P4XBt;i+bmG3k)M6{aOwcmY`)SbL!XZO53QEK!v')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_min_of_three(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
