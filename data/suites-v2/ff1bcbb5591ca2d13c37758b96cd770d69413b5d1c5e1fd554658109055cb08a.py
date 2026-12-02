
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import parse_music as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EBPjB2r6i+tJu9GzXnlx!sDy3>EZJ};yT4+_Z6@o^nLR11ySVe?N6j~%h4j@%~h8yAo@B#Q3+_)fd;MOAUoH+0W$okKC-pqT?GalRP-K=&s@y4E+H}C!4d%tIUy)XWnnwq*W^J4no&-1D9pq<)HKR)Y4+wm*(4nF-eX!c<vj$8=(+u1ugdhqZ4E@;HjYf*nY$~t6o_=8@Z!LdH<%FTN$879g`N}6~qX&4`l<%2CT)_l@`@D4qAu&*7w6l4>}bBD7~W+;H@wHoDJ(vDqy5=Cgy`*nFvphEqfD)lHOmNFT+H*YvIY(i~_?U0-S`5(|y0LSSf9f{tXx_%N^k}K=#4Om$O7Z>HDDPk2`a3jKOl@5l$4Qs?;H&EjvaFAc|bjJ+s&hJG4v5)wT8Y3hJW6Zcehy*Yit)r^zS!!(^g9kkd0gGkDkf9P?5LJo3vx(pxTs}Y3QaGclNE~%aa}nS!^M&rhy3jctQ}SfO2NsLbgUwGk$0E>a5>Y9QicTvkBG7<JSYkn1VTery<nx7SGmJn-<W<m%AmoT}IbiBhj6G{)(^XYbc<LeM>>M0Et^N1i2mr)B5(zz>MD)~DfTFD8#gcXKom&y@eRJ#*I3umAiWJO<)&`N1=OyhH0<fFdBLTLDACto_AYrEms#}E+VNkK@fC}FDMhJL59VMU#dYFkaROm|IkydMr{dH=Ubpd-3*n+06pwnCg;p8#LZW7L+@^aQQK)wv*d<mlRx;__R1>{6vj<+nSwU&KTuvSgA`5X?Ez6!*N14obRh`{$12EG8YOV*Gr1m#*HHOx>wC~;w$x?+=v;u%&A?PBVXSh~(9?GsFq2)PSFc)(8x{xqL!F!Ye2ePrlBIht@ml{7~Nq*)iRmrkfMTd-yva&jHFU<fa+tb0#Fn=5(ghc8hu9Rh^`cI#yhJEIS)mfP}z$huaaB9IkCm`<7?T%lHJYEeY2yc$q#8IrM6*MpzQt7;1%=M7ufq=Kx~0S{s&3sT5IOAtNut0kZ2cB%RJl8<#h#9qgdM4G4z<Iq?V(-*&v%8d~MPO`^1xvwf@<bu6SEl>GhJ0c6Eu8XW@peHPsTTUVBdy(wEFsDgmGIomm5Zx8L_!M#n3?g>kbtH=6M)7hhriqegNZ=FZAkoD!{9ft|Qm8~usORfO&-ZCr2zm#7enKZGi;=8!nq%qK2G=;)liX{Htz#-<P-wt7Ta2Grnk5IA5b~d4yi$;>Bi24hFs##swL~&k$tnUCw6WR*FP#NPQEc=Kwtn>tC#eqGlbc>7YFJO(ITvI;srrd-#Z6geSyVn+Q<OZ_oa)Empxah4Pm6d4R~xJ%o>{P4)uco(BKdglJ4Q>cG0H0ioW;VuI4*SngtU+>3Q7fP!0t<m{>T$WVE(O$b|;e66#{iZP7GAcAkWT9Ml3ixix`P4O?8&Zm!@XS^R^B#EL;<jHSsncQ3mncFcu4;Pvj(5(NA(M3Zs{pKzbgzE-zQ#(AxweN2&GjANegEXrD@JuC9^KcATS>*3K;i<7!YX`&JW4y^WMeRA48huNckvEeW!-8n~lA+M6KmXhkMgb0+%Rq}I#Vf><gts2O!lMwD$W7GbsEz{cqHDxo1A?+q?k$x5kYv!b_~``f+ig4Fk{p<29SSWQ#$y2@rOLcz0l0<A<b|Cs$ru5ENF!TfsnA|ItYf7EQMjK$^9U6RM!#0~k%j{)p!h80*~CrEGD0g$+Xu}!j(xz`3FVnej?25FyuJ%q=H0+#o{fUI5cqGbh+#TP9evV%j!2A-CUIVf<xWug0Yl&*d-)%R^@-#bv%$#yuNtl_<f6Yf<f_c}n?53H$Lyko+?4hj2$q3$@Dny|BC7MW!^A2J!QOAVm+y(tG4Cl-Lk`?^@bY$8Di-+SJK)5HU;R41;liE&h&khq5pQ6ad2Jnx;~y}|YQ*qQ1>p>w_xg=eAXV7$DE0)SPX%94N+-h*7FWTsN7KILZ3*Lhny&XF)vj6h`QKgNsBMBxKg=`G$degp#e=#KDF3y<7DJhCC5`*|3SVT|%S?Z9laD6bZf*CMKPC)!x?^<8xY!d+x?nCc{}+;WZGh4F>GZwF;B$UftfF<MpttH%8a@hd(cws^<*rMO9r%nV<cV;{J<7ZwV)hpA!PsQUFJsx}`_e?)9MiKk;5PY**BeZQ*Eky6|<jbgauj$9X>tc%~O4Wm*dEN--T<`A~Rk6NT_D?}@B#mr{E#k=+}-BTd%UywJ)0D=X3!$*j2+KI~vVC6Fo4t>El-X-RWUYml$feU65oF!^DhX}#S1n*VQ<ROhC%d_`)XTri+E<VvsqZLZ^BZgbkj3cx!Do<*j2CJV5EDj4SYUUPA3~xGlD}`k5cGWkK$ZmYME4BuQb%F2T=X9We^?6dyy-y}LPFBhyH1Q{QPFgp^56R;f#Cbh~kkE0y{4olST1d`6M>IPu7S>|7Xglz$AO^pVc!rF^`$Gcm;mtvENR6N1nwU&|){&S|dX{7!gQy4~-76*Gfo&u_ppU&pNTS^qq6GcnyoF*)i?2mWPMNPN>5e0K$wLMCeBhd;g<$tlO&O_Dv;8R>9aX4qGoY+Mk%=?Ld1qNod-I2kxG1SaB`{wWTXjNUMw7sh`O%EeT;T(qhO9IeJ4ZWSb`bLJY0$QJB<@S%Br5BJ16bdGBTgx)5XXhJ@FA<c7Vj8Y7HS&*93mVbuBp}4@6N$dl&@0euh2jY(TKEvHc9&;Rv?HB%A#8fkuEP7(aQ94dWYXp2K5ZF(VfB}&|D^NaYJUAVNKptBi#AVO1-5Wukgvxfi-E`*9gq-MK*=FNu%be(Rd6cn-##XBV;Q@zh5u5z*D=kJ{hlvl}h|4dAI;cX#C>6$Vch9IThG(t6jG6h3XW1>&ySW0%$jWJ%_Zz2kr0}k1){KoTPwf>8$a&V~djQKzsOieJk`ddFOM<=+Fk-YFUXE>QnR(jpdKV6(x<Rt`&WArP>odsG5abLz7&BHn0!O6$kZtQSe38nkDu6+Q{hDQKd`JO$xjOcvw`%3NA*u+^7}WW22oC8kQa^UbA)pCa#&~l|D3VEs2G~FVyYRa_B`++`4FuQKBZJHGW}LC-PJy(@LugtNd2UZXBDsY=!#l>U+(A2NE8URj&SY9@LHK^I5U!Yzq~wTyQSGT})~}2M2<i!p64TIy^xcvMI7H7V*d={<-Gyi*PNj$)|1UdO-p_?P@^nG-NVISu6(!qC|OG@d*R&IEhQQxE6O9H2<PNUN&wA^3O_fXgOc3{&YN-Cti_GfSf_pk_4gx@Oz?#0mC6`jAup08R5ek(r$PfnYER9R;b|_dHX|+C1x72u2P;hF8D(N5)#iMLnM}CJqR1TR53~sH*4h7r5RzY{A`x;k318NPV6)|j!UM!EZ)uNhv&b%XU1_=CFUn7oYiEzth;V0p)VB}LkRys`8y@Ro}9~S3a~=ds}xD5-!w;aZSvbo@uaBve?QY?!N~>#XXAJHnuy;tR$XMDlT*WET4Nvs2vuJ&RBw>}a%e5;0LH(?#j2t>b)3SN!Io=y6D#N@0;xY84fKAUDcEUHmp#$#fJPzlF9pgsX)5+>{Mc~U)tVJ<wLPTR4-a7c6=_imR2!q;>O@f0g-*>u8u;4d!cgbX$aLcZCHqKhaWv;F#|Q-{UxxOy;(Cau;}>)c-Y-^&^*B+!{{et3&TI')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_parse_music(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
