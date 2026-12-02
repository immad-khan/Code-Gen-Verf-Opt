
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import my_dict as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R%Wo4$7`NAnaY9OPc&JYz1gb>am|gF~UMdg?iFpMH(v-He2wAXQf(@t>vf!~)Rs9G0NGnzCp;Co<>V;l<&8ZxEta>pQu9kY}p$EF9kNIZ2ubElLf%veV*M9TO_x*m~_su?NWHOlpxd&PD*T#ybc1a_n)@rda4JpYnbunyqvMN8@$)G}V#LqRH79RHM%@rp$j7I6?=nZH2mUHD2tQqUI*;4tIC{Lbr(@s`UjZV6MJpSePkAK~B)K{i-_sH<x{JqD=*3dXi<$gGH|HQW0HU6D0H0csSB&gZb-X9`bws4Mg{9$Oe@Q_D3!l_h2{(s~bx5=n;rZIo^ly~LYvF;Aob_}-3al&38&sysFP!W3a1Cq0A?)c%CzkTi5xx{I~IrQPPGYNZAb^jsiM&|Gp%|_30b^+bci=pa@S5L7T+7%oP?S>XL8QKfYJZX7JRD@#VgOiDa(qji_>tw6$!_l$1p$mmIW}dqTZ)J8*PJ{c+a2e@X?w!Nc%iAUo9UV|KIsm=krKE85N@C@!@s<6p<d58ND0Un`QqpR$y1TQVP1~xUZ;-c~RuW{<KClX@oB=~uqW$pTeaTJBScUe54B3||hib@l?`bJ8Vaey1plH>l`v5nvcDLG(&`H4a2Vhdt51^(}T(U{Pqa>>sT4c0Z5AXgEIK7h<s5TIr8QSiBzpBh%m=X4EtCY}5K&-1!BG}?_@|TFdsp#MxD1$gJjZR|)3{V%y7qWNL$w$Sn{#E+=^wlF$@$$eisQ56HvS3#5D6Nyx^i*iOu>hjHmjtrLeTt?tkm=^BAWZX*51s^L`n~YU!uiPM>6<G{*FNyh;Vm=n5<Yv|>0}pJGNuS<`^72UDpgd|FbvDkHBB?!FS@r^QStDaKQX1-CA(s1W?45h+fvKrD0q@dwPdIjL)A^&F6(8j8lurJR*aHiR5a5vs=BIbdh}u(k$!GUH>0-{(~3+CxN<-J@xy;V`t!_Dvd}i&yWhNY@%Z_(yyp+aUE0SPL&P*qeqPMWQBdd>Bwpy7!D`Utk?wB|dh4-jaGB_`Y&2e_6)m%*8&yp;E!#3}ORLuKgr%2=i&f&aDjBkkvOxx?Y`tWct*TZvb=5M<W_1z0Lu4$X^YD~g^o=NLZ1w64bfDJ^;4T0gR+=QJ#HQ;Z4hJC(laEIl;lMB%@S2jsk!Hz>c)&p=X3P!NARDkYD#PfGV3g=6^Qm-4e>|%7SkbuMtH)3xlQBZAkg7R;1{4UT5)(8BgVuI>faV6Uwb3LMtP~Q+>lsN+7qXnn{rTbC`#=3QyD71sa@x*_iGJx(SZw?at#@T1n6qH)lClxdz$F1L48vZNE3!Ej6vL8GmP2GjL@xA!faoeEL9>aLpb>Bm-Gturz1}*wrT2^&_ZEfxzK((V@ac)Lgq5kX``yFogL@wD5}_1TsywLj$!WgO3xP;+gPPp*6M;L`66hQ}*5y~MX5QkFmmzOaoAZNsYmf0jd46*9!HX~pW&mAuk{zus-gU(Qn|8AUqPf^Sy@D?h!oQcGaiRb~7ZagjzycsyhO&BTXA~o2Mkvq-%cg?<lPNl&Y9SWs$)rVKTkV;;&4?>_!=<BKCSe}PUszb4!zY=;f|_ueb3M+Z<5%4C4Xj`n7h22L8#iaKE_AXd{5~-P!&eTc#XOId>$m&itY1|Wruk0R6QVTOjWO3F4^sY_6@l17P0ZL8RmEr_!>$-KNV0Ib2t$S5@#fK+!9=efrX^2U0i(APj($56yK&JHDXMDGXPcvj1O&1Qqm4d?_)H;C^Mw>%6RX-g@F)frl}A8nfZY7hf%7B>LK2J&@D<&J$b9;pC+HrDVkjkUp--UMtIi$Dh+-tK7e=XX1Z#o~(U*YKiX>79sgYy*BMIAspgF+zu+(~)g#ISwsPx|XwDoTEEw<^vM?$by0YFK=fNoE$mL&N;-<raYK(qoxb;)#EiLgJDl7qu*G#+a>VJ+1P68!(joEcR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_my_dict(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
