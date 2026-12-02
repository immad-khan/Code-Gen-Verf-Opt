
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import toggle_string as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EB%Wl+26b%V!!e$nrpaBFM5;S3fkPsWPYEPPkOeg7g9s(qrG<i%q&+dfOX2c#1E53jY8zdfKMj)}y53m}30EsV{S&biw?Q&PyRrW1EVsAhYT&}ux?z!jQTQ0t>^z`(M^nE*}{)Td;{r2+4I?8R%*CuAB?;ZdBnUcJ|v@N&Lna%w4cqKn&{v=nt-)<KRD7Us!tF1MU|Nftz?SAz)^PgSHOTUg4?u}2}pZu*jH9b=*SE{voV|H$S0bP=n$BWG;OUo;(zpu5{H#WDnciNrZy{G%geEu@|`3Zf1%j5x;u@NqiM?e?I51Y^3(Vug9J$X@g^kH2l=DyyN+gn{GL!VH|Z9*>d^q%XpqxsbE*D|kw4h_b&HPEx81+?*bGB25qKt^L&czMT&m&lD~LE{}GRwFlZH}-DZ?NBpTNH)!}Mb!1)w$G$(yn{Ts<2l*h*yQm{3IrJ3waMeIlx^ei;g1ljg61r5D}98p5;QTgTm7nPm6<U*P_L@5-&pj<WM8K$p}zW#V*X9pV=pBB08;j_lj1*u$idLZ;!kogq;U9>{FnNxZ9$2P2XXR$=po&Is&AbQD2a=UapFMeAsM;kw4{;YX~oWlPk8xd)?d(e1q^8`_JT$25o_+Qs%L%<jaaXD)jIo6&C&ZiQdN>re_h#8EL$ErUX(a`J5Kx#9cD<JvpX}@m%)OL0QT0M;$<*G6~Ihbv_6MNYak2@7c_#ML^lh(M+g^TVdb4Uof{>T)5+0d$M+)WP!gN|zZb!LN;v!Q!PVXk@doF&_yYRiYVck07Uws)W$`OcON<*!JgUWBalUiO7!0q*%D)`5t|%cPoPfhqD!Q?RiWT9s9Dy1dQuBZ+slGB{6<8!Rq~-}bq$<m@Rc0~ST^@-DwaJ9-NJOwrHf~?RRPJW2t#J-m399TD&?}f);GSg>=YZQmb-op`mdF;J08jsy$W~bvmjA!;seU5TJ#T#Ko`@As1*(=_vY=9dDyDCCqv8{JzDC9pZ)N<6Y!)NQN`yX^i-}OSEaE68GNPCW^~<6oW2Q7dhtCsWMDaO%q5x-#QP9dGb1UG)lqg3*OO(w0krP+Tyv2Y7T<G3nSUXv<di99yTB^z_rm7rbYKK=%eNktXfRv2lRp^Vl{sbgz6i}O7`BSgPl{{M!e+?E7eHA;%GKMi760*Vr@A#|8cqqi!(Ewv)HaYtNptpDT%N_s%hZ>dTp+w}7QFEA@9}XoVKaAS5ZF%2K`py?{!Drz8Cfxu{T<+lr{`1sP%+4^(5Qq5|;;%xjZ;2i=GjCytgM14KSj!*8w%H6egV?LOo-)6GaDoKu%Hv3|zJG8o1MAh}b2YvCZdSG6_IACbW_aM;tZ2dQnR-<Zk1fNgR7a8zc{H3#d87o;N5fciWQ@`sLBm+df00u2H%A>Ppyp(GtuloMnhS;1t>Sjet3%Bb{>wo+)I33Liz})DoV;gQ8N|tZmW7$?I%l7|_T8as+;jH#XrC3@`05Xguj0>K$>|R=fA*>Gfwe{P=fvc+6#2iReMCj+qy_o_HJV4%9ayzCG<cN;y@m8$*VZYJ*PyqMNOx_RLiee9cMGVuVO}vI|Lc~CWE2ZWv2i?1rtdx#${D%Ck$bGq=3(D|0C;w{Qx)JT82kPM0Fd2SXo_Ru8!RQ8it*9u4VL=EHr~5AaHVR9^GFgr8=(VNih($ZqzLq)L8mFk%ayL$qfsBUA>pjlY)Y~`Gj$K0RSE?qpWkRbF{AT!fC|lYI!ZLx0ZKIM>8jD}daEZ7c=$NAy&$1o@3`$@Yab`OZC@a<);-5gR^d}%-E;9|6+Q#_)OlwIO4BOmo&6`f76|DCaZy125Y`FeHIeFf)V1qJ|6y6%*-_W-AN_}0Ss#WAYEqi}FkHY^Fg}uhcB}9BEE9%9Sau9S5f&cdbmKtRIKyE?J8YmBk&>%|odYC9M!<7`gb-`3;kyfD>B}P><cc}K(RUa8(M?S{f);bMnhf_MJ0Ta^3Aq`@BXTdYBXXe~k=x)rBR59ae?AUWcNvWlX3WPg?GEUD&-2#Pp|k)2?t9+1o({DKI3O8XO+o{TAxx~=$h9mN=^mJniCoJvk?w)%c?kLu1XS8>q;bUtp=^eJ1VM&&>1tdz*roC%U-UZD9Kv-OyyW8V3jjZz_KRLemP5FagO^hL9mWr$<>%F3JDM7aA_T=d22u1phiucWTh~-t6oD(=k&B|teSEQn9s+_@eWZqOJ9-GXTk0cieBIXFtdguXrcqAGYhCFq+YXp*3k*kDw(T?978nFgKYGnue2=Oaj$ZRt!lSNC%bo6A)!Dp*V<u~mbbMq-GppA2)GhBsfur*Y$3NB}>G(d6W>&0c+={$T11ocIGKxH&6DmHf$SXdu$`2>i$fLDO5Bs1uk(x7c6Ao7-8*X)?h512mB87S4CLC@iVX#vgvKRR)qsoBgwh(9_RlG|OGhZ3S46N^m;3lc!B^S-KlEQ8b&-+;Dg1x)5lEUr|&-++>n7>;z;DPbH@LOerMFU2Fvp{u0H-^WS2)?5>7=tq6j|E9q^|gPpQ_4R@{j2p&dCtVm-+jJs-^$X^<jWzGykWS*HfBolS}1+s=e~N)cYTV|EE7+@;x(lJOsKPsnUd5VN^J%?e@ec$sP4OW;5;HhzPG63yHZX&BhlzcUNM9_glMO78+8Tz|B|==|GL=i5JKuT^!q+${W3p(JA{y81pUH~y`Y$vr{Mc_lc~N>Nw+9)d|XZS9YrQTAZxd5XC0uK&i?1BdE1Tcn`v9OADRvAf8Oc3J?D_cQ2{Q85bGxO20CQ%4}iNH#G=!N%;y+C1+OnMUHD47y!OB6m~RKKzcJkkOT8oae|3s)Is')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_toggle_string(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
