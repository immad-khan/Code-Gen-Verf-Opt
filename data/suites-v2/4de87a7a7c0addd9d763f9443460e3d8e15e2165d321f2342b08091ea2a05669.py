
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import start_withp as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zOK;jh5GG*EBP5W%4t<G3FBN~Gm)2<&^?)pT?8zaBL<-=zBvSm3`j?VF(|y=x-`=%%3#yugWj#AP`_0TZvwmJT8ja7b=OggzcMJST`{CpEdb1vf7hyX589hW}_~X|+xrw)Fdp@2|CZC(Bk7uPVFzrYFd=ozZB7Z*FER$%px>+yN5t2iU5E71wVOmlzyi5LU$KYq`!@uqyz+-JR2-dwzirK#Qy6GrfB)9a)?EdnR8X1B;Q3EG|iSFQkV_JM_L*3d@9N#Wd|1w&Gf2lu@l4JumakW{d-No%9zK+)0DYKtgYd^7#{lHTcZ>C)iiC`Q|Cg5qL2)2ulbePF-GJrxwHcUMzm>GhCnIR~i9^!WJbQDmZ*%SGSPvl#6B0+W{=kP?nb0=b?aX-XTE9sr|;ZkDFJ2G4p8t(xiejS8xlVy;xwDppW?xZQVtf7pLzjda9F92}|fjHTgqFLkt#ly0Py0wCmu^I9hS=}6>gdny|Swt5{47Isx#qcuY2;|lUEU(ttPOYVr$RX9r5~9o?B*i!H)Hzt3I`>|W#x<j22g*FqG9wyg%dbjoGa%;_%A8gu0}L3<IZcD73R7haY@^?$!Ab-B0<-Q3mc`!iRyDVXV)#MDUN?Eu9)ocl<T{GNs2|1XRN;4Yk(5u>NVKW|`Z|WYs(@Bw7DBULAxMEtT;yaXFXVYpo`jec<7!$*Ew8!ka9{B)`N-Bjs%ogTvhFRmTGTfuh0Sw0lT)!j4}4dAHPr$*He?yJEr*T|)ChG}LbulQ<DL`V)C<PE9MjONERq;^B0`R{1ITH|@<umu4#?S6)XIU%N48!8gqn1Sv~ma75CgqN{6X70qpT;(yjln02KUEST0+&EK~m1P3wwu2F`NW1oL&UcyQ2vB0}5UUos`2#vw@{9+bebo0*)yku3IQR9nF|E%UQFfnvd`8)}wVAST^Y=Ww~2GN;`0A9bziU|3#dX5|vWcL8Mofc_7~Cfk{ivw%#EGTV9q%hr(T1rH7L;I!UHKHO*&)DBFrVn^75A%iEJLP=d_g#i%3pb6!AIUS-!-Z@QmS1Zo>rt3@<Ou#=k^feeQ&Ms_VVmRbaslyI(;P2SK`@O6@<v}16QFrqXtx>ca+L!%tS=Nja9>Lk<6J$LuiDGTTW^QsOF()VOEsYG=|fE7FlPHx1mrHKEslG5A2&wQUoL`i8G!(2u_O5%b`_m*$w%$Rn`^qPG-<KjfSAE2&Odq}4kDpg*u+P&&K#rs+1pG}({T~!M9;QAt0$*jT$-d4={y++!zz!c4JW-Om!%gPrROx|s2?YOr(>1kL9pO)<l31!S`3L}=z{g4}aBY1I4zB5mzrki$ujpCTurWr>u@H%<>uN&rn88ia<3F_9MXRm#rHVHZkI@F0+n>I(#x{ubNi6<02G<@x(FNJev8+^C|XZ#Nh_cLyNJNfVvR!q3VDj~3qWKod}lhDKJpKCcuc(D!*-Nw+5>QPDK_bjx-y~1+Vh?m*xLWsocmTft8kd<#;MXS)engL-ZH{wXOmzf_G#hWZ9y6f&D;|&=dWUZpN#0k?3*eq<5NC|NKEd<r8McxTW1U@4z3;h+L=^s=h1w#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_start_withp(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
