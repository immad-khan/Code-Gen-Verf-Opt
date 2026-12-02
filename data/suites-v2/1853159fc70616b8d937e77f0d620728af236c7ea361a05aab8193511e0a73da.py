
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import capital_words_spaces as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q-&u<h}9IqBCXi!c<!P+k|1(6CZm=;ANZ7J@MZKu+K(wK+?9d=iDXX?x>bO*&mN#vvlJ$sPEgT}-IiSe#yFD4{l!oT3TC*ONBJ3rr>d2e=hyFInL^JeC~@6XTo^L=k0e>yNQaCGqTQ|Qm;&{E5;8oK#3`f%R+(iwKYTr!P{sWuuly)wU{HrDH!<s5V`LFgK^FZ%cIdrz}3YU)}`F=n+nV+{>DZ))l%&P(V5kSm}VFsp%k5y;i{?T-e`q3~=*7FvsHLzAo-X+~d@W*Q~U)D)wn)z?>zrgM0q1^7Bh7R*S1h5#A^co2RG9tLQf|F~mHwPvA*DVk+3+a`MbO3kh=H0yQ^En*HmsXnJ#+KOSWS<Wdum^>K|2X{Q+8=!p$kXr!X1LP+EO=D;tGi^a>CZ7C?S+mg-(6Tj2cSY%pqe(X)G|*jxHx!Eqtqn<>jP@Tsif87|r=(iTMnhX{Hm+%=HF@%sq)WClMyBq~7!3hD27*EOnUd{4@0F#xhL&(n*6njO%Wj(2R;snShL<f_7n{0{9^)K!2LT=h-Y_8JfXD|4${XrG_h?zOtxJ}MXCp7I8>ZdVYc{fsvZk6ko|9cg;}^AC&IBF`Xe^Mahel&XlJVf*0O$_?CHtkua?{k1npbM|`uSP~eUNOqX*(}V4ZxSM2>`wb?p3sOK-c{zJSUaq%kxXCN=aUH_DWEe;qp8zt%6bld9gigb9kL-VLh;Z%`<*;Z`fvEi>%s8UG`*r*%tS@p=|_AD>&?10iPMXn`%~BuR|{^bC@09oWj%EaeYovot@VK{qeuNN}Fre6h+ozvDU)5f{vDajA=qv(uPi^+K`oMM2F}qC-bshD>}kfsy8fVM#EA=W_aW%@<^G-B_;a2_&qD|f))1sLD>6fZZjO6RaiA6i5F0{PzuFguDrnv(w8DZS|qt}1@wFA0lmvU8J6sQo_w(dE=<+$nP`4xB`ms1OYyu5>1i!fi<^7aBgtztoV;WTLNX{2i32gXDC$E7iZU25iW_Cb0M~DP$*W)k&bCx`hWSS*TP9*v!3NK3)VwLIin2h#w!}y(cW_eau9b1Y$o;ImM}TNb+VdUr`H*8`&m0ST<~Q8vtYEP-%=c$uu-9E3@fhWe0$@dIMe1RWI|XA7;Hz^J&_s`|j9J0pDG1cYta9c~a&f7zgd8O{Pi-_8(KB}y8U?;`T#2G3DhnWw2a>L3(-3cjWmFU8A*w>qG7E#HLC??fK~GL-#fwn)#lV%HB}OQyi4w%8BKDf<>tSPd&PMLz^w;nca>RLjwcuD!iSxhYE9zOUT~M^o2=pqoCM&AUBC*b5)ppR88Y~*%&hi_HMo-@h;%e16GVHYL2W!F(G!wnC6Av1a6df;dmjvja@a!gBrjJYcE*<!ePX~%95>^!`$>4K`&O<E9{&MU>*cEjUEsvPVHi{D6B!kAwfw)+8et?&z%aKQCRQ430GtEj@2A{hzyv-1Cx7Q<fL&R22p)052at3k>lsPHOU5cdG#J`_afczVl|BFQE&6Q@XNId9@7KydVuHY`jJha&X?RX{W5Y1vu?aORaV+Z5ZSR~o0#uGB&A4Ci|Bf|595Hzz)!=(8Mp9(vm>0EI*0*Xz<vb?-rY^ldtA%PJIrcxt8w)+pNS8h5xRJd|8=-3dK+ZlDP<Mc4mV#SH+lsM7i2^2Sq(z%wd^xIuhx+bFa6I{}@0`Z;}60b#(?*XQvS<Yy>Q3clXWB<^$OrrMB?LpLX60;xVC1!cJSiJx)HV^muOdAvIMwmYa3I6UM6XWX)WaMUNb9>mMSmS^%`v-eA0(IST_Jo%h1gKxTsQ8%XMeE8w=m#bB3Q`&5%P_x0AeLaMn-zBMd4lW}AIaVpbH6Q>oJ37Aj3wuuoCz^BheGh_e0VMhrkgMLZ78n~wGi$@O{5@=G8JmPnF%$@Sy<yc>|p(}`Jla3?19S-ZG)W%*r(%^)PIF|V!wDb$Gs|`b$7w#VH?B~@kYwWh5A!yhb1NR-R-J-1ZmB4fs9PG5n8!e&Dtqv^ld~AIqTnUP)(-=S^W*4U6{>H>u)5OhKXcvkGb{EEl18UntrL<^5V5cE*_yGP9Am0BUB1ukElB&3U~XI9TGip`9Qh9mwQzmD(OX^D5!c;7Hhc_UIv1~Ro8V4{ia3mrbh!13C-q#oqk6lI*F?}Vt|nIn;kiSXFh*FZoZR!NW%R^vCYXoWIZ@pxScjhP(yY!*DM#=(`ko_N|&2736~vIkivE-;q{KWH6^R3;_Y~J#@%5Vtq^Z?u)jJLrjaDH>}DZKAicnYv%Gw=?4Jrsk6CnF!YYyksrz6H%0{j&C<)i#W&SDqQ1;Q<t+*jH!tA$3Iz{o0s{nYe#L+XQ<C+5nS5jcG8qpy0m`f)IIPAFQGEU4Cd%ojPG+@)%vm^1?n8jcn2;`J#7eIJ*sRX~l!7$hn5x3eh=G*EOSHxG`#k?ICb<3Bv2$7nmmj{gVQ2pD(z$yEYw8ap$JDrM19zVgw&o+W~`?L@}+er4?Z(pBNwv3_p9-qRDYPFAOib(;2KzAe1+j$rQJszDN7UZ7%D(Ov6N*!u%?<?Ae#TDK!jjX$Aa-EM0whMTk^d5fV*p~|Pv{m+~7>FL8cmC*20>htpPgd}r(|fX&NsN3Uc=#jlk-b*~;|q8@>hEq$MJ*xvg9#vI{tkz!NIk}Lw(~WrNBaQNg&=MB4`*57l;M2Q>(f~lV`tu5`RaAD2&ss2J@!i)$sJMQJx&NE9HDP(ifvE|0fK*7;Z7t#^((elcW0o2Tv2PgmIJ=dXJcH5fXn){$@@v#B##%;sFrFp+;rT>sxi6j&l7Q`*iKfBkJkQ3n5_w=Juk1w4Ccn=2yS*j)+Aa~ej)*x&EG_60rt<tAQ4;9f?+fLXJWv;BNnj#2S=?IL;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_capital_words_spaces(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
