
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import bell_number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}41dsx!<8W#~zKv5JF6%{lQ1QhUsD59W%0w##4C<<P{JA$Ywsjd4i`E*;gn(K1bWo4^v)v4yGt(%?dRBNZ!vQ}HSQ!CqATkCRa{?7A!`LSnzoqt{)-uLr<-plv>zQ6Bei;s^F6FG^P{<-HnEu4^$0}Xasv|x@SV2yBEv<FU$2WhJu_leh4LVTGY0TmPZo~0v!nm3j12V;F8f$-*QguElC#Upb(u_%0fP6&E;=}P9~%=Jo%Br9_Zv0e2+!~Uvs**5oyVQc6t3Q6!xw;{%umyq1*>tSgCESr-~@lLsPvPQR3@|2q@T}Z_R>}^HHPtaP}|Ftx>(83pYlFiw8QrE)VsaUnl;79W0qIU*(WhVdAzkBsi1j@8HGHX&iin%Hkx|8L%6&o1a-D3quioR~?Bke1?o46<ba{SKnRgur*f8ng^<K?bP)6@Wt{}KL))%n-{A|ZkD)>uGfOI!KO662cOW%zR;MG1<yyA9o$%ZJ%!RRlNfiW6IT&pxTAaRj#ECY@t#tSc`S>ESQ~4jPgx5b`nuc=RdL+dPcm5hb<uTG$9XC1Jd`AxLLmopP6WH(<1-zrP4SMHLC7;XH8A$!|AeVGSPAm{fVNrUr@=F)i?ZkH}i(ypU&M(%2Z{W8DZ5TQU?xOK(q<qL$3q8FPAY^UxS02g}p3QmwgO(^Ll-*2ef~7|3^eCS(q!)#?)%RXVe6BxfRo#Gv}kQI?1aR#Cxa;Zc`=?oo+~cYfHzPzxAjb+=<}b=lZYI|;s}(yC~D?C-M<D7S<?L^M`9h)1~xQ$C^0H_(lX$>F+P(F^@N3_(y`1GmgLj|Lj=7Se^y2+zs+{pB8HLUEy%j3QPxH4Wh__VC~3emvv$z}1TE3_BAU<3WZ%Na&!)LS$qO%s_xRzbfq1c{C<aONDB%r<bzIt?n^p{n{L?f6Z!@BL~k#p>>SvtwT47veNy`-HFeVMRl7vFIh~OGZ@5@DfE^ASPzY1%Q~IcoK-`}@M%$0)bGkLa0ep-zo0)-ER>Daj>!iG+gr}pm*B?f+w5D6TIH9jZqYdUise6OkADWJKfAG%LN(2Azo`AJz#XwE$=ZLo`cu@Xr+4?DL2QR+{FzZ|)s?^W_1X|bkS`(n7S#>kaH!wT6z{u3hSX`^Hw6ue)7~0?s7iLQm&ORH%%o;_@cmCjGhJqBf1rl5(6%@2>~NTt)4>fibR5E0I%9h^=F&_YtJUN+;pw1CJ^QQfPDfzL@uBAwTHKxC$CVbv@q99j#6Yn-kY2GvL2YmJ29ks%k3J95Lx<npb*JQj|8rDa^a4N9>_fzfXijuF-;^tL-q$q4JYf(XYRCg8qboVbYX(WcGPAyAaH%8^?iTw0*wPY^&-a)PbS87TZ(GEr;>qC+f-PacIc~<i49uH-7J-7f^FdEubCogU?&oouQWyD69}?jzAy1}>^~x^-<i~W(VcvJm<#{YwAU{<ZGJ6|ike-)d7?8I9)Ow+OqVs9~?OZ*~LIy08)P_I<ZVqh8g)GqZy`uOKxfFFrJ9BX5@ayc;xeNNPYeI`ZO8zXI9_v9@fmx{0GG@JuoNx#0;)nU{M8rsGllEb?JA|E3ZBnGYW&b!ofxM<*sj;W<JkJ-7CV>2*wRo{6#b>NRID|4@a%{!#D7aU^cTM?waD0HPmu@G^=oz8&{rT}H{1bFHaQfi6FkdBvgNobXM;8}nZR&a!yBr<P{>{9~yo@+CGdyfd*+cg$#v6@$RZC;=-QQ@f74`6r5`hjrMbgN;@*+QS+i2^U=2V`Qa>Kg2{LEkjd{=oOBVNkCaG#5QR;v<+sD_Sfm@vO5`4~7O4upd~`8N74r&=F{+$mp{qv(=}aw$j{l@I1c?dTc$z-&s{Sv}D8BQnB8WGllD>KB(!*`<sPa6iJq`H6<J>Iq$U;LTeBIuO9v7$LO3;C;i{ReuF}1kVWElD?pM#QJ&1Nbb_Ob!o?F1)R>T{`~&z4mb}k$aY2Mv65oawdRf3;QEC$X>1=N4Mt^yKHWDZF>YoaG5#dWD7;X%C?VLil^jCOXI2e*u#sR>eTtTwQFb;u8RlU_HfW8WscFXeB$Elvl6O+6t!qk`Q#=?km`9XoJZ~gpN0%Jy#;jDQuwI4=8WVXtNSD});Jug%@(&?9SWSr9hQs}ziyO3e8ObwjLJukhpp0Sc&Ru2po(B<2YLoegxEF2J@E1P^MBYh0C|6mO$!6o@+N_#-TxQSKAuUCrV~IlHT4EqHv?3Zp<yl|$@vCm9d2O;N(1j(Y$`nG%QP#I`&IWK|*amY+Le;$H*PIol-(iZSf`YL~0_Jk;1M?6CGwUJcruIw?AIp$^PxRU}(SVr|Oedr|3(~KLd2F#Dr`yU$%?^pun4cXC$E5=6d<|3oi7X_2ufuE4NFgiq>63Kci+hXvQjYOm9_@-f!PwW4$5i5Clyb2?RV4KCkO2=z)<?+EmeyY7j1?if@LEY*$^=J}b4#JHeid~Q7YlooLmtq=HAT&j4Yq5sw)#udf3{u=_@R(etFb?^i(}CA+tH`R)s=DOaqVZbRB&x_$QODB;H<A`NW+tu$?$!}{yrO1udufhv7GoeZRxgDL~%FO>$Rl-J_CbamJccZF+}wz_~d5IRS5`lIHS$a2;#x9p`$eB@EzDE8O-RnDUz}uXN1}2E7!=;9ZAFM;Z7EU$`7lFP1c<2O(*+yME~M{QhBT3IOR-wAtjIcB4c~SdXdLN2YEmrA%a~U>ZZ4KU7)FgIz!tS5_#)PS{IvM&AiJ$t0B2>7!1zD+1U(_XBp_(Td5E7zi#^_YNB(VQ&{n_T7_bzw`LrOcz5>P!5<n&InrRJ_*KHF)oT|iLH!4E47OFJq3#UZmWWc`Zn+!(Nypy{rjqFCRjC;SblYmU&jp}1HX_j=t~uCe?>?ARPpMFkX9RY$1ewA$>4Ov}V=Mg5(1P0L#bK~Hg#4~{<}unbbw4vsP3}VH>pQneR9r{aVe&f68Fp~e2;9da$P;?Ld_+W7{##NUdL>OBiLO1BJKIiVyZdQz@hD5bP9wqnZuHunabS+std#cs{<x;+ZQ?+Wl?GX%heVluZRp<+S#6t9!%1FK%L3=Sh#TeJWqILxXekW3*7?0762=sRyojMs!kv9}f}lnhN*%wH*umb4pJNsTAi2Fs8(F{RFB2PJFFiP^p6VmL0kpo{69FfYOVEcjbrmfrVtZfV1GOq(L)1YQWyYv6NAXSCN!XVOvKkLc>hsATC9tsP^juzZy;tU?pwD>MPc2JC-IeL>KZh(4$X&%ribg~to3_U}*}9nVrg>IO4++;#fIVkIp3qb3U7W@89J?guyntYRoTmx6%GYWb3Tn6&m*<M=EoQ%6kBlCI-_k13hiih9*o@law%<(ssTF!_5x(sA-aUvg+itci?u&$dvbo7mFdnZY$P0Q#zUT>M-$bvoCRO^UyF^Ta2cZV}td??(M>-?Z*T{w}lK9KYwJMGC=?uSk9rEYdbA-w6gzyZpR|n|eY}XHLDqBQY+PU9%J|P6Q#{+w@sW$+PwfB9<n8>*a+e<*)GR`^9K*oZe?-JguTP0j!;WH+C-<PbeJ{I{(^j^aq!>{7^TTJkmK?D3gbd7f}?2BfU*)BEM-Lk4XHD$%$@fxDK6+x&j%QgLWWrQ>yj>iC<=(l`U$uFix>PYJZUzq&i8;}SP+ck}*P1NfqTb-1AgHMDx5~jrisHV-zC}dgA*_?8eq%aUK{{x#3ZXy')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_bell_number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
