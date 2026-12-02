
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_ludic as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1FsaY&r^9mnynv#B*UHO3liowL?nopa9F%w;ZfS(c?PxXd~0oI8RO=iJlG1usaDATlI`Ag%-n5+sO-NDz@A5=4TCgb;!Rkq|^eaG7(rOeBbtAR)W=L5}o~jW)aU^z!-V)iyovdG5L2bJ6$r@oxT8Gs}*ikMjM)yVHkz2mj{(&#yo<`2Q@%$H&ian!-)Fy@wlkUIT9Bc^$Z^Hx70|0wnW4Vqd(ET<+to|8*Z8{}#9-&zrF8`F(iPzy;Zm^Wy#fj{AM*rS8|W8`xjZ9!TW=@}K~U;4l=!F(`*Ba6`=td*b}Vw*&6K1Z__|d%=Go{SS{P!SgPp!dHO<<M|q-vpXl?6r6@;XoWWT3@*ZD=!GE|h7lNrNtl6IxDOBDA$Z{ttiU>tJj(a@omfbMR7i(h*awAh6iT2BDxe1H!GUIIg|pBBUC;x4&=13K6-MDY+<{r(32_!+86LwrJcS*;weG}2GNeH^6u==k0%cGR)ldfxG(sDkgAV9~Zs>&}7=baEfGM~K_hA`UU=3n?tHw!$WJrTda6t|nhGIAh<xl}tPz^QE2rX~{dZ7=lzz__>1WdwBn1%<i82!S!-ks%J*Xz;YTi2cpcpoz11K{Pr^C4ux*MV0D&o_XV2+ucx*B#HdfHT|kZODg@U>|%3IORRxh5hh7t?LL~*Uk#Co}H)uU3-n^7gE3lS#Si7LMfC%CDcL#G{G5Yg-dV+uEI5#gqv^+rr{3Ug$J+%>+lq!eJ7Wb0LhR6nNR@5PzL2t3Dr;wb#M~SKqquV5A?zq+=4rB7aqbAEW;XXK-BB3D@cH3NQZ1FfJ5MhYB&L>pc&er9X^9@xB^2k3S%%1H{m{b;W4a1bPNj#5+MoF!39~65Bs4A4nqahLIa$FGtdg{&;?gu6sF)7Ov7DRfF)Rkb$ABxZ*W{76LKLB4nhf(!3k)D)6fAIp&NQ&00v<SZo>@B!xDJm2|R<eShfcFPyh$uFdT(rPzqIW0ve$iTA&@epd0#N2u5KHZo+N22M=Kpyzm%y?d17@9M}g%Py%JZw~tOeG(ZzHLo1wvPUwSvxB`Q44aQ*#=3oI<VI7`AQXIzxvLP1=;UJViB~-ylXo54)0iAFO`e6XZU;?J#7Tkvw*nqe<IR=mdX^;tdkPk&r3RO@Cr=b}xLKk$y01U$jjKU4L3HRY4EW!$GK&<btT_+w=AssRx7Yd;SDxeY^XofDh1U)beS78*c!yTA~d02pDScPX0`xZw7;vp5XARF?a1dc%^RDlDHa2`6L2YO)uhF}7wU<U4j7oI>&JR65(a6vZYKoJx}IaGifYM>6z!g;s=7hwn{U=nV?G<e}L#O~(Vhj>VW6i5XZ<iZhfLk-l!DQJQYxC}ke52G*%({Kl7VF4aNYyyuL(jXTKpb(0o1j?Wm95@N*paVLgABNy6T!#smhh<oSXArZ82MsBZ1}@kS2jD1_Lj_bp9W+2AoQ5{I0Anx-(=Y>GSb;T&PUJyDB4mIIav&d$Kp9lPaj1a?Xo7a=fF9_BK^TUsFbUIe7v^CRqTgl@AOTV#5B5O;9E4+V9O|GETA%|ygG<l@126~^a2w{q3(K$u8?YmZhYu-`4g293ltTqnLk+Y*D_nqXxD3581Y<A`H(?s)U<0D|^2i|xQXm~%kOf6>7~F6i8lV|kp&c$m4_tw3Fb>l&3v)0J3-AaYLwquO0BMj5d2j$qpbTo^1e}C3a1I7x2u9#K+=6>B4-4=RR^SOly~EQDX^;sn$bo#Qf_gX$?Qjvgpc@8Y5^ll_%)%l>r|<wF3DO}0av>iM!%--ON~nhhXoa)T4ws=1uEI4Khe?=&MOcDWcm~n$@+ct_@}Lk7z#*uFI&h#3I-nCS!2sNV8MqH?umMrNAM~6Z5C;j62<eas*{~mqp%kj&G_=5ZXori?1-;M*!*By;;T}AM6<C7}i1Pis>BK@jWIzt&!hSdiN5Boop&pvy44j2_=z&p~gjsk1tMJ6XwKTQ{36KieZ~%&-1S+8p+Ta{?LND~g5L|^3xCS?10qADV21NOOmUfcC1qDz9<xl~2P!FfzG_=8axD0(T03$E~lQ0c);DvRF^8MuQ#6T>hg9{4bFdT(4s026ELK8GYC-gx-48u4~!W7KGJgmbL|0dsKaX~U<LKYOj5h#W_Xn{XNCtQSn7=$61f?F^TUU&vOGJGULGNeE@<Ul?YzyT<SYN&xaXn=O;h7lNpahQPHFawM52x8x7Ymf>q$bx*>2c^&it#B6Fp#v^MA6$cRn1pG#3v)0JtFR6`GJPaK24q126hbkSLoJ+yCTM~4&<VXT2-o2T+=6>B5BFgSmSGJxAnpSmIk+GXir^3wLkqM)J6wP+7=SA<1k>P!4TyI6h=F)Wf^^siB~S_#a2y<Hg+Idu=z>cy3ga*hcVP||U<p>?86<zmk%SUB236p|Noa)Aa1J`)5_H2LjKDP*gBkF`8a#ohES^T#mGwg8TMBo)R^&59zTn5}c*Se2>&RKxir1!it$3|?ZHm{5*NWGsc&&J?cx{T;ir0$Qrg*J*t$1y(SiJtk9rZk12fE)|>VE2ertYWir|xI!e(HYeex~lH?x*f&>VE2e>VBr~r|zfjXX<|He%rMBdFw2w@BQ%QBVS-oe!o@r#QA%)F634CjF|8lSl7E0^tG-dXI(4kn}WWAzJk6f=qu<e=$nGRg1&;jDd;QcE9jeoJ}Brb=)X!q-(N-)uT7CJG9q7KJXC92WjvIijIJ{*a?UVibW=uGMps5RWprh9Wpq<US4LMxH)V8XbY*l?Mh9hdW%O4nqkEOn75OY;B3~e**V|Uf=zEmWb%sUG8K#VG%IM1I%IKzyu8gjXZp!G&=*sA(jINBXjBd*4pp34J{wig3?;o~IZu}cTzaxx$qTFc8jlsx`fhGM=OIk}hvX=Cl42Ax!p^%pJc3;vO3YmsN8VYGBWEu)-D5Rl~X(*(jkcL90p^%0`8VZ?)LZG3LhC;8xQ0RHz^H(@`La35;VC+Q6bH}~>W&(Hg1MX;d2=+Iyh4+HBtDo9d8MVbJ;ws{rBCaB?BCaXoD&i{Qnj)?ut|G1};ws`Q;+i6^BCaB?DdH;PZoi1@>{Q=V-!t_+^*!}HQ{PkHQ{OZ7J@q~HJyYLP-&5Z+^*!}H^*vMHQ{UT$eJ@shPkqnS_tf{)_e_0HeNTPQ)c4f))b~t%Pkm2)&(!zS_tf`HeNTOF`}IAqV_W4nh5s3?PuWvxjF{3GIKzHuoANdXEZ$(ecYyOq=b_HS2s{rDScu=g!@q9bDd9eI0uT86p?<(*FmuOzu`L9?s4(Qa#qkKr+o+UrM{jS^6B^j+?w2{LNBE*WA>Gx$w%!lc@%?xccbY@&-uY773fu>Oeb9}Axxax|kKI8!s{R$_P7LW$^=~6^STcjP9zF`;@%5HkI8Nq2+Lrn|f$wud`r_*(X6d7x_3dNCeEX;iMobrs=z<YlFk-r3L>G+cf)UdNBf4Nj7mS!L7|{hIx?sd~!3gMr5nV76;TMd2{-d0KYMY#x587r7(fwcPe&b7QCa{A<!ce7a=MDW5o|>wusj8`}shXOqnyQ+rsi~@|s;Qcqs+y{rs;Q}}sj8`(nyQ-W_GzktzW27SnN;61^*!}H^*vMHQ{PkHGxa_7J@q|P-&5aH-!t_+^*!}HQ{PkH+dh5obJt8dNs4@me5S~!$fw9>ihPQEihQQXr^u(sXNr7^e2RRg$fwAs$Y+XtihSEN@_Bz^oA-{Uzp!w;p(WKYC~x-pBioesMQ^Yz^#+{3W_OY{b9Vxp{$)7Ui~m+3dr#LNZ^{~S_A1>g-J8<A(!J8XDcvjGE8UyYz0$qXy(!%*-7DRj(!J8X(!D9&E8TC`bWijO?dQ_{+`<v;$%+5x2cJ3riq>a>Du6~z01XT$Sa_Q>uJhl@y(<{o3fv{9hdVhur)A*vrP9JS(c(-F*=))Ge7($jK|3*7db?)5T1L#PrN%|3agoMF8W)+yMH&}rTx1#-X<Vdnk!f6{agoMFrg0HyT%>VPgpZ2?*_Djve(k@M!9YJGjfHle^fTM!PvQHMZK>a-sIYLAXaCN)-wET92pj}jY{(k;Ct*9n-rw35m~H%qo!GnSI}zCauflfxoxd{j?Fi5D*AT-r#0c6DBe0}j*IZ6ZIwF>|=5nUFoaS<x%bDhKn#*Y}XPV1tE~mMiX)dR^oaS<-xg2ONr@7p#G?(*!p}CyD%Y|ub#Gh>bFMw5B_$Mj;KMCg~g)e%k-{$a=VdsPMdprLD<sTtU')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_ludic(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
