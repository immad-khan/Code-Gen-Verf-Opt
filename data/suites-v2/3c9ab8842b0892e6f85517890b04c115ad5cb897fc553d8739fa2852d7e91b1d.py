
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_rear as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02z&2HO95H`hMNlszq)|-tcHhM6O_$O^nK~Nx#ffj85qd}|FN}?$?5~)&D9Ji;uLDBTs7w9W7Z?dN@cgbDO@?VnEAh9Hp%h}zTZ@!(G-4B24?CgB0eo*Ka*1orcC04Kf0Bb*ypF@@0kCbJk1c6R|J{L`mXK!rJu~}o|N84Y_?4-FJ800(X!x!{#{V+sWb?gv#96xD`A|;FzpSRPo{+%D#bF90I<%)bw{2A#$UAiIG(A*A(I(=^*d>;2fI~t@PT#AMDmn(Pt8tbFLzwzQhzQy{ltNCJyHUEuG1cp-^YcurwEmkMKGqkAG*OB5y%3C^DF^NdIjTDCqH_3Ew!>RA#j=K!@$SrK#xD$JJi?!9#p5Xo>@SOn7=dR~qYlb{$g&ccm#_}G-A5?t&VsJ>sPlBVI!c44PP2HvFLksO?$ka^-Z(Xmvap?LU6RbnQ126;HZAP^DjXx*$B06!s#fsP?^i%mjG}dn1aLPJ($i?30zqss3nR4+)q+Al!5;bG<CUC=83)<M9*kmqVs=FZ_+cPfY2#AB@wXk{xMrACg{%SVC#uRyz8L{KY52x5%h5_k|;FsLRrnj1pVhCGM@(I6u$~AV9{^DKsaOahc4g2lF9w$mM{8gChszW3*qs&~Qw2ps`d*dkz&^U~{?D0MZ@Yj8Q$&C~#*P!cvcZNHX<GiqEGannT{9raY!1|-pv-1n;K2%<$97M`RroBoU5FL!hSUtaZocP&Uq>Llwai&?HiruGD@n<pC_Q`*=Phqe}V75<Yz0X0Wazzbt2GX#O76eb&7$J}R!^U`O2f-~iCab_j-cW<{KFmqbxdcBzF|Fux@<l-T+P!hHu|NxSi>T`}F?}(6m&z3AqyCK5F$%FcMe`-G2<|y6*R#?7!ga6_pwWo1iQ(A6$el4D9zmbsmyt5#lDiCs`frVyMI$3Q7<T!9zu+i*$gwAUlxhV*+gsDvNU=e!o7hmqpt!rB9`x1MPnc1h_`{`xeIgVZDUTxMls=4<^I$~2ng0HYKi=~f|BgRK&=#HJN96C6{GE}%bMkl5^xfdk)XI@E67AXR{8{i1kd_4!Bc#Oc1QX{mC=&Z?+)B3qP+1riIScN*uv5R$xgVl*^h^+#hb1FA!J`ChY|_Uu;*%RG;w>;h)***IyO$@ru1s_cQLX4spzQ&NS2NC2g~*0<pcm7DDtI8#3R5O~Nz5Ircb!T?8g>BvWO%x{PwGr^)-?rDSG(p(nSaU?jk}ho`LJNXT0G!(<8>z4@lMwnZ*Oya@!OfPGz1z%o7s}5v(H#SQpVZAyYw>CS>r&^tW@k_PPCPo2Mc;w5ZGw#vEaak?Fwd;A<5=`D$J$j9TplSw*>d+h=n|j7Gg%pkd2GhizK2iUr&szh<-I<Nr-%9x5TX&b`fryf!At`C&ma?Gf+XQXu2B2%&^{Sfb#Rq^xj)7Sz1HTyaC3$Tz*@imy>%Mm{$j0rR+W^GXh{sqh!_vla+(WetymwvE_-K$mt9KJUOS6(m6>WOO}hImS&12qIb9Me!>rT*Y`sSsR^$%3&>NK>~g|s>z4+lEo`1L+h?dP)kH#Z2B)|Iq_}>L=jy_OY(St-4q}g|8D5jHK!6ePCIIL)B+Knft^M&x_71?8wB87NAZoQXh+;rQBSivb5e<wzHr9~AuD0TxM<w1_TZ+?Xh_04WAVwXuG%P>NduiS%;pMiB^6cXnB~H4xgxdENsO>hcEhhKK2eU_gm62T<u)8F(Of0=_PA!6&Lq39LiFH*m70$J$nED_$x!!grmp06BdBaK42b*wt30Kk=8xy%il0Zc|tm>E~iHNfZ?tUPv5apdc?qsC}zHZ{(as9P<iSL)ZA8(i<Tgan~b_aQKMTLX?UNZ(38xd78uukwvL=t`1MZh{&YE|%i@6OhA`gnM+4Mi3#?DSqC)T-7Gx?V{jt13sRCG|~}V?STo?21jB&hbU-Gz_e3U5<hgn0S35#o*g>$-Z2y8nHQ-Y|&9M1^aUaJ9SO@sv^l1KVnfej8%~G7A%m-8g9~2eVUP{(PYPjT@4M`0W8<hU)i;~O=TmKOEpZRU@oP#+=c?pSxpP>NkIqJl6Ai@8I~$y`RvzdN`An(gbx)Eq3lg`cy;@`q83oQwQH4CZCchOrBT<GYI3!zngz2<E@>J&tu9y<EtD|ckcZGEL-;@HWqqt4pKYzW&iSI6&6-gKSvrEm$XiN`x&Y5@vLmr&l7`Ll)=)n;elrJTqMdmij-@?<S_qdKFsZj}&wi+-{mQ}+y3t=7gE+t%B_|w2OuqIh2f<ARryN+!4ID-*+&qIv2H++dq`F3-q#2t5wJuJwNMe&<GH*q5oz<jd*Q;!0fhN{-g<-e=N~7K5lY~bzSP8SV$|*K-stTNB_LoV3QgbqhpAa%3mI_V?tx>G*5u4MKWx-PN=rryrE@)QAZ6beo%A1t!ds4Qn)dFqBR8V<HiayO~*}9s>lJ90aK*PP@hso&Y=Qr0cXSj29$%&W+ip*)>@j)B8*{j8+07m~X_0PmKO&w<-?xl*YFYQ(O5_G8a1W?=hycAWmD9ty)H1)f!rXfxxwE<SsSTs?*sB0VvB`dpLdEO_zmJ36DAW=>wx0kC4nqNOn>*XP%y`m^-x3MFDa{@Z5L{Bb9EZ@>kO;(*MO8Va5j3hScd*d*p<@&>tB8-ssR4Yyzu=8hPFRtLYLGBQmbed7BLrbR_8?Qtr!Q|xA**D$Z*$T?Y>+bo1gq<I(&?daZP<w8h^(QI}wP$wv*f>7>G-LfPaH?J6oRk~NV{<tw7i&#*RGtsW)j~3smuATRnIoOztS9x4f(O~aG+xPRo1!p6up5<95=-<-68>F}2AYYL+NA#<ifZ-3WTiEL{{X~9gWm')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_rear(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
