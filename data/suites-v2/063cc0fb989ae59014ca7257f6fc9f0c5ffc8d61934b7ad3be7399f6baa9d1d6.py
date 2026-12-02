
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_Sub_Array as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0=KL1-06^#APs|MN==g3YZI4=P#})7Y4XLRmH0MvWq7RT588VY`&jxJebi2MfJ<Db!P-3La7l5ruk@3i2<4wnxE8lB<XB*;9H*cV;s)``*5pKb!h<up!K!nfK<snfKnjeecck<x;7%+ga{Pe$Kl|(<-xu_Z-$#7=S@z*0fmT`(lA3=Hsg9QFDQx<&Y98NsOvoC5LexuqlZqfK!N-YucNer%}mc#C%l+u6M;;@ud=4XepetU8(>MSXG6q6bGfVE&wR9*A@e`YOLu7;#W(FCL<x)D6ZXn6!3q(`+)OnRHu)hosA}fAbPU4w&oKD+?X;Qi7PRvIk+GQ0%T4u<e^iH+BcGkP8@EYWJ*^DfT|CpUmxBGkABk(z20kg2ma~y!VmxW{pqclubbiI>K8w~nGc%bC)J-HogNtR!fgll&#f$;_A<oPt%Mg$N-}e3*93re6(D_*lUgfA$5uXMD{DSxO;3KeXuWF!P`7~6f)PsXU#rjdDAb;)>t%#0A~hWvyir_4KEi>LjTRGSMUUCFyuRw}8ypPhS6=)%d~vwBR6ZaLZ>jvHw8o`!U#8z5zM9*9YRke2FIjzHK-yz(j(WU{*|eY@?`9)GKmIIh@9`cm+RH|QOT3SbBp0YAY=mNH1R~WC=AW9I5n9OH+oJ@~)yR8^h8F(bZ40&7y7VR%D2iNJ@-OFkp)IKoT%|1(67e}8y3Gvjp0GB`!9y`~%hUoOi;i2dze#K;2cq-{rJU;95|0oyKL{mi1VHvu0X+r$fRB<B@W1nLOUR|Y6mkqYBgf6*f|S)GHKF}@SmMD8-x^~Ayv~_7YKcpnPJH5O*TH__AD7C5qRUU#a3{`P9Z9_X=Y3+n7cGwul~mLhAI=UGh4@HjzBhb6I=|zit7FYHaEv`-R~sPvE;pt%MmR*NPF)y!YVxm{)jVJgpJVY(^o$MJCn>rE!sD7*5XorzKT4t)2`P$qK+Au>Plp_$@|K=-aymfqD9@OaA(yQZB^?0r*F{Y-w6a06jecDX0A`q}(ePcrhnDj{IHE4%OkJWe;-pYe1W^S&6iG{aHx^xZAZbqb%qZHlBzJw<z~Md4<7uYz6_52_bWRm<b}X{pBtGWQR%u59Z1GUF3Fdy(oY{ZEytFL_iq-0n9aV-HH=!U$%6dF=QX)vBbCix1LDp7Zv?(3|rD}6MKvgKit3t)W<UAuCBTAuqZQ)f$C{cuHtuf)&p}nah#3XAV6cHi5?HM9EsJ8Hh(muxyg$jg}I$aY09;Z?N?#lSg$eE#VGX1DDoMXo?H!A+n)RAfV1=2ngC??}N6NFG*37|vS9xefNiVgBkRDC`z>YBmuvzog0OqU2hdA=OW>bw?!9J$e*rE0XqqYRrhtwUgF5mL)1uk~}IF=XW16sR1rIPkN56uhW{9vq^R87lx5C{TG^-PDz(0LGd{v@B9wbIpRnLuSk0n5>?dx+Q(D{bq_Fs~y$(X#Ee4Hsr!sIU)S<w~3wJjjc@?c!w{4S-s?}c$t|kH-Gs1t3CZq^-z@Wh-aa2^wZ}Tcf392q4I(;vW|=3>F!rNrL#gK3bg%(bLGNlqc-;ax3l5NDRg^Ko~*6ATjD{@V&hx@R)Eh{ctt>1ss*1S$V3X1DWGCs4Wj}4($@af!|ZsBD7h=e?-72jMQ`+uW)3;m`@-{vi`)KM7&>;MshdZflz}*!Ic@5pN`EM)wZtQikQNd72b!1*{C@$>n=ha')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_Sub_Array(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
