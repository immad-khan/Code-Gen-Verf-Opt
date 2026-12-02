
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import similar_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02yO>7%Q6khL-?Oodmr9hh>N|69z5+syUK?s~QapQuL5IZRs1TAipsA+yS!6`kUN+5ASNL&gC3Bi$6qNj3cIfMg(B60!_5Qz&&tF44Mz@>{s@SE}O&d$vK+N5oz=grK#nK$#^y!qaHJIjI~6r~*zeq>W>{+Kcl1xOmT>Zl>pBs%KXpjAZQsH^Pqr=TCcb<rN);>W{LYZ~)ABMAN+@aKVa0V&|teem54!=Y90#{5o$&A%z=`=M<=Ij5wn(55-7GegiH&2i3tbcLBkqi3N8!<Nh}5Hv1>d0-=Y!4??{kM?pGd;u}<1_Dc&_b`j9#G>xX?((h-GG0&i3gt+K$pMEPv`I1LRiI+lL6mQS3^sLXz6a#*6w=}Yz;#%lTA=}VJq+X_&vfV@^nTzu1msa5L)a*a@clH9GLR`OPLbr#a8I4uHmx|GWnvYlYvty@T71nCr-n3}^VO{0V{2CL1=45lANRJsvcF9cD+etq(~GM15brqA63?Eu)Y0*giG}*Y`e?}g$kC=c5TrBL7j(pEkyi0fxtJ=qdBA(Z<H(pbK7IGi&mPY_STZgu-;A$pKe=U0ja~iY@*4+A#_wNLPk*i)Eg4TdyZP(CtB;h7w<_=4JaqG^l5wU!_w(ByRZGU@%Ew<_I#Syzs#fOJ)6=ibj?G%?$>A5*7LV0WjS?EPv@_$=>*eK*7iQ-ztx{WBKe{^Bm|C!u>bc`9Q{>2|>VHX{_iDIxyv!-%t0npwMn0iopuuf&r~UOZ;3p$be+5>Fra)^yg5oC#o(bpf#kH71d}-a4Z;Qy-L}c*3v@>!i>9N0Tudf8DnhQVDmNGiM(WqKlxqe}IeYml-R`pnVc4={DtujAWBU|+fTC`S1|NX&3zr7RMi^ulJiFnjlJe{<b9D)MzOy(dKIgZKDo<^qKIkpP~KK$(>8(|P0sc;2*nX%gx$E(FeX1Vx}90tkMOP7oH&}gm-BQrkc=w78a8qDbNQJs55r9d9Oc%d#-i>1Df0hJ5^p}puDe+@>%*^5BVk`v30<0G7%ygsv9CR=O>=SolcI@xm`Oytz`xz0D`+VLiS*xlVVUjf1IV`eWzeaX!+=a{MIJn|I!>wZ)40}2NbAV%W0CA_ssOhpOziwqdrYoML%+QjEke6{4h5j=};0ok~QpY=Z(>O9maXBbPTG{6XNNctF%=&#KfQo_7^8T+u|XhNG9DN>A0N!c$X2TH`I%zL@JY`MQepb~<Sm8*o9xD5SC;WFm&^Lv)PBFogiY!xy(b$07LD2#`^KLi9<pI@7+AD=unGik|7Yon7yR64RezuY)^V)cTRX)HIY6C)!;TT!Yp;X%M9$33zAzz49MOF-WD7-$H@<)PdE4HmmRpO7-DC_n*1eu_=XL#5#obtsD^6B}`%0>70;6g1>dqfCwm^h;D8Dtbz)^@>DGcQN2I_%(<Gs-vUUXn}uNngZpZ0fV&}0#J<YWVd7!?5F0Wt;`=mJofklOmQH{6q7S*xZjtX!{|y&-+Ya8EVs#JTopW500IW{hQOxt72jB-d3Ucv7wZ2K$Th(S$R|uFbm9KC=gAYN5(@@--$QVvY_=glNGXnxo!V^9f3wl{+47cdo{gV<lkhhSxs$j%WV}gyYc{Hj>@3EVLU}Ma%F>LX@KSWc1a3x&DWHVMNw~VYXL$+puav;#B_y1e*aq@FIVXC`?I)d6FbK;<P&GZ7J_Ut0jBtD$jEhqMe(=`^?IsCB@=5J6Vdx^`UMgF|q;GuDS7IQO<Yp%XKeF**YVKlMf2L#%&K>^k>%O6qArB9~bnDiUl5uV4%1<}`d~S<OMClEfV}oN_RG<^nAjF^}=48l%p|D7>stl{>u5ZiT>okZQ;T#-Yqn|UGzHgGixrKIF#dDc7E|3n6E%Mls_l27?1<raHg^>=fk7HkZlc-S$0g}|KD3_}mLo27YtKXg2x<l)~s47NBdYos%w-p+2*FQik&XsVloJQZK;MAAgDiGD8)cb=g2zyv{kXr?Gh}=oB)u<&aGNVclF9h=NYh9@nw|MH8Nr6BdeZ?B9=o(1c1*8BZ2PB^gdVeAU<3x3ACX|Zy{$wI;xx0GK?RL6io>vbX(EULAf%F3DBhM>lo+n8$F5VJR(9#tkcS1!x?d!?yx-iwRI9;OK>hE+SB!81;jW-#!1c!eA0kE9lWd')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_similar_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
