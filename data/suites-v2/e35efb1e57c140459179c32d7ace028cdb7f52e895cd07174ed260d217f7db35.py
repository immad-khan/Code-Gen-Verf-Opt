
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Diff as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~djU2IfU5MH|5ZnxbnRU4wkXc~TO(W+>`fQVbrwj_jB-Gra&1EF%W{OW>AHW3k@)R?FsqCty*h8MLls7(xE-$*nXAABG-CMG_tH}Sz317xG<&bgd9ch1lK+aDgjF89pLnKLtI=A5~A_L*2LHV~g}ss5QrR>AH7m<!MYa0|d~01E*6fi7N!LMuQ!0I*FY;1@_KuwQKeKsU^V1HC;50RC&km<^<MD;H@4lMT`epu_}|(Fu?S$N+Q!fOds$x9~V;67<e9By~h4s7O^%i~xOXoP<8}RLUfXm`NHFD|bda@fmYdJGZ=JunuHnwwi~2nd_dW14+ePVnQ*iFnSlVd6GCb6=v^7vx|vTvj<pp+5oa}WTV2R&;+B|_rYi<YR*XFNY{$QN#q!WU%l|_0W^3L1<XeQw{ihtR@jBl(n!}4lS5HB+2lS~lxSQ!(SmFlx7?(!T=vVgE5puU@&hyIga}!GKRA|Ve(2@qb{632j6z>b-qWCEx#x`?XD?=!Wy?L83s<jPTUjc1Z(F--?$(D(<zJsHUjFByjoI>F%Ud@7wkVe^?^$xt{^g5osl4jou?zXHp2(I@?tJOrZ_bZZX$qfYRzJ12WO3q&6wJB^U?IQ&z#RaPObd4cECyHt(C^j`mudf3{bygSf@2t1ja`9fGXR&Xpv^Sw*WGAOW{#z3j(Y*_0T@(yYt0h=B)Tl&@Ya|r+HeNVMsi4Ea@1SglUD4H+s8+ib!RQ^Wb453Q#bASczxD7H+t99>c7WI*6&|lIy`-5qZq1-45E~@#nN;onSdljq;R5Va?s}c@N9;uLj_UVm&6!E?3sTgC3*P!>@Jbc*v4XedPR(HtW}(?@F2iSE>v(tukFqZos?Hfl%%Y;>q8MEFjP#|RTv40L^K;D{FZO5<)-rCIId=1HQv1iWl)fi5s{5dZOBCEpG$o!77TO`l_F%bP%;#yw7Xu)S3&8Ba0nPtq_HGp{r+>?mHr=>&M%euLY%VC;%o$99l$8SqX5Hh;VEK@n-AQ$a?=exx(#sjtzFCC>>Bdg065ejsY(c1{8VG{Q;o%~VsV4vK}Af8it$s8rJiaUES@Yy+~P!*&^;qeY|D6NcGr<f+$7lk-hf+>ZL)EIF)mM&)H@q$3}KaK%|i^C!Zqvazf_L9qH!qu*{28^M~NUq@j{y%yPBWAwp+KAf>*+5!qoM89|?@3L=Y<#^EFh)0m2TD%ke*|WJw9Mw`VUyaMB~3c|f&|@!Ib_>Sbiw|M3|mf;veYoV?cd-I1B~b<5$%)wFpGRuWDTw<hmVBFH}l<XKt{lQd)w-w4g1(#E#R96pMIj6DedGa!3by8yB-nsz+AKXv+tq4Oj6yIiau5b7$7sM%)PiD>j7Bwjl<V7H7_d)IYsGA17+q#lWPe6)~RX^;fH&x(NP!daWtM3u6&_b9P`%GX=6^TKne?lyJ?GdLQ$J;*wK(b|LFNoAfXXy)+Iy2MMSk@1qCa;1*CZ&j5}&>7P+!W3~W5!uMp5F??kiWYz3x-%94_5<t#fVXFbXY1<icK@Y{1xiUxO$TCAv7HdU-7fYbtyzwqeMo2ARBbWo02QG=#%tvzfl#xHY8IfV(}cqwPSN}c$#QjhHSIY-*i%T*t1&xm6*;9XJclx2pmS5}+3$bay}@m*dNhGTNmUG;hhB$Vz>EXY)*axy7-8L^q!Pu0w)Lf2)q$~c2y@IUm_-f)yv!wQ+Cc1hjXjte`=@mkMvN23wMj)=dZva#sP|gDa#{;}U;K9Qp<$QGs8?g8DycPM$tcuE08uAETT<$bh{$Bqyo#EzX<i3-%_AtK_blT2Y#h+*o2UBbL0^_Zf{+lAa6HakM>Q}-Pq)?dj4&nj`viNU7%<9_P86ql$WT`zT{I!qD~U%A?ATsOt{dOK*UC>;I(BY(I`{aVt=rdFKgTL<dmmdfwD<W+%a+MX>*nW1cWtV)yf9ix?iscAjcgurojHWt-T`<I;C+C10geJ30eBnWIKVNtdY~&iOEvDZ2kHBV4*@;^I0bML-~_-KfGL2}03XS&^$x5;C^|K;#l4^2g_)orBt)e6$RO02u%Qish;QCg{^}&jgmP~osaGdS<(eQc9kD;`x?C=Ye^q~*+DWbtN4!ahNLVtajk1z0G?z$l7w#UBagc+bcpSfe3h)`gG{EQb+_FnCKzv5YB1GR+bM9{H2Y{N(oz2)27*L|nvf?+$iM1EQa{+mYIlRAi(X^pm{h9D=O88<8V1<HZch@@>mh8U<nDL7R1fNl&f%w8e(-3tMX*vuY5#CO$E+^<T4h)7SR;DR3>lJyKExO7qvtjYNm5bF%TXZUIv07<s;w4H*Z%XJs@fjt8q?ANUkmJDsBt)dHI~(+)s_wc7P}FHgCju{uO`nh~H`KfFbTke!q4=h^&of4X(h=d(IX8~cZF-?Ho8WYk`osSNNLDC+')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Diff(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
