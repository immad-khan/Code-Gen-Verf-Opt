
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Volume as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G#dsIw$9KT9>T4OZTG7_6*><%MI2It<X<RDb?*lG#sHtb5XI31_f2(fu=9-(a8vRWchop!ZHPTR3g*=nb)sWi5SO-x1Pl_Y!bow>i?eQEyq&G-CX-`D5!{e7<?20;*+rNNT;Gun}Z4LJ-W1{|S&TQGlmof<5NL1PWqUEul<dP!po*Po(bJ(3(e$aM>_zNrD6Hy>z0@$@wES56B>C?4;ayP$RFHgK0(QW<8g&WmnRs%I;RqpbtV*Xk%gKcH&_IXIAm7+f8g#?|GDnFR+7udE<{j^-Ir5ZJ4suK5_8Dp8sCv|Q4|`%I@tV`h^_(Sj|8H@gqpo$9*??v0{;7MNLZq6HC#Yg2s>euXQ+UiCG?Ma@Xk3bP;Blv=&F53p?{y@?udFK6XIz|vY@eoWPq!xlQG8&K}dWf)U3oW_qxXJ=4HvBLMZNg+TN?)t~9QO<|Egz{ro)VI8Pej>Pw%CN~eDnF#k>*=4WfG%>@w5~L-->k#_0_z$PI8RzdtShS&`JQaQsl=H4Mv#=tlhGh(Yf|=ZdF@+4zo(U6h}jcx1?BH;zVu{^LfOXHtDWn&=Wtvh%Fpwe$sVuTSH3{;I@jcwu1^|JJoi`soJ|F9P&RIc)83dawJ(5tu?LPojHVpp<X!}Pw9F`**Rt-eFFOVzMhsdinK6PU0*nJ&JH>__LmN9#J|+P%04AybTouGG$T|lHgzzr=**{CxN3dgH0)qqOd>Q1HghwkNq}-~)_;}Jx0w*F4V0>)WPmIajQuH?io98>c`rFSZ3FI&{xWVhlS}7wgP2$E{m&fCwUKtmMes8aYPUY|~pH399eu9P54|1lQ=FBlvK$kh6C4DSi5<nN-%Yx?8TSS~TTy%*q?hH}!vCOYS@^^uYo6n12%)SV6?(^K?EL5|q683vY2K+I$pQLWHZMsp`-=EX@u=&hO=GKA-4BI$0vWQ`16ICPo1adUs<s6u?oygH0QG)V)sGh)BX!i^|-MGPW4`$|R<}Q(`icmIZ#EclT>!~S~7PN$K*gQnv(W&$0`$^X=EG&7$Jrx`85*FUIdz%E_xDN@}U<_=H>sIx&_oI-=AaE69_8#9KSu7B*nFl9SWa-CX_-~WODfjx+pm<OZ`t_+1QjC9ZT;akjw^eP7dvi7>cQ-~dY9lBI@!m~ux_iWoce1`VDbCSl6^AP#$Q7+!aZay?5Bn|>8Nfy$$mOR*R`-%&?aQMnr5Q^d{b{UW`MVVY^*wj#T3?&e3PzzvtyagRholdNrQ@wToX#dbK=HzOu{7CAA<!3qm;-+k#t)A-mU|1l<Jxb!Y*Rg@jG8$;?daCCnHal=fZ!t3bhxJ741oUdDFFoa(Z})V%;)TPnu4E3N*>k9PaX)0u7Mb)dLt63=H4h<zWQ|`#=)=*fp2q3dq-cHitiT)DVT9h>u-z2dIa8iYA}UQo5c28W6$BkfItlS+|7zxV3p*rgSy7@?<#S7kMX$)-czl^^!dOq<7kA#T?DEAVJYOUgm#Gi4ry29L4PRq;Vc`F;%*@uWV8(#?XzKQC5IAr$(I=za0QRh=`Xh}YP{bDaSKq&=Zkiv^xu{K3V|BP=X9mhF7G(o3{(Igq=f%?Li$1-<><%GnFT9O!G{*8_&gRC!W;D5UZEU?Tfj__>%PvQ>+LYV;UGVB&#0Zs$PbJM-^bHqKDS-jk}A;8fGwceu6n)vzpOKiI0K8=Ee|Oyp7ot7;sJb@Ag#<crg%l2i`dNROPO!DHumrl1*ZnGzHvaEo_Ke9N{#LayLV#hLfo>SukRAT(kmq3S;X^d29_pioSvMRVqn({s$7_AbK*o?cJ*4lFF#(Hy^%NEGyi1p(563f_nK+9IXnanxXGpamF!*(78z>&+w1PCL1M5!GvLOZC5<RvlmGKc8+({XQx7bqwGv0e+216b9@mwT@JDkO$A%_0!8`*karJq<39)(xkV-Fn_B1;B7fxN1F?oz2j}jrzsq)KspNK}_l4UUbzPU<&l9_N|><MsN^Du7yAm4!bt9PE<EF+>4R{dxKYGnsGwEbvZPS1cC6Zq~@{9aOaEbyWLmibLOw>QU^%?!TXHb=^Mzrc*l*t^a8<wlIZ7YM)uPxqmZ>#_paJ-vDk-77vsTJN6=3u*Q7{~xa(Agc')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Volume(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
