
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_quotation as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0>0TW=IM6b{+!Zo-m)1f`X#3fIt%c;KdjN>Cq4h#;T_k~A&a=B3lD!#dfW*^Ip*jMU%K|JD3~KJ}$ipZZYG__AY<XJ=+FQPN5giEN)^pX2X*=lBdKbY^DecID&(`xV}O<_8oV1NijOR}ieY1hoL{_B#|qKwWZxy>|d^1pY1}#1G(3B@(Kz#bGsG6)vdB=ThhGXD*@OgWnGT+;flo08<13@+b<Zi@h%U3qZHmBXDOnT0burg>%uU((}z*m+rQ~uFoVRk%tH1hYk%~u(k?8fQaAeQ|x=-J*I5{*H*W{gZmJC-|zL9O<Z*&Arsd4k}UmBVy%<X?{Hy9>1P^dlq$I0#ssh*7eEgY%Dm_t_I-*RX85t&?RC&jyl_dMl?r~J(e;7XK8RMh@d3JSaKN;CfX2Icy}q&i!`ED^A@T&MbI~@ECxh`aB%FUKxgxCbIi>i)_In=?L<#WsEZU#rfKUirkAa3D=E#=NT8(GI8Xr{Zo^Bd8MXqIb5eBmk;(If_PQsh<7&~*X9WZb@+>13ns`PHGM_6P|23`qAFc3xu@A`q1ldcgs*L^b=txkF9pomFwu;urEN!Xb{4aY;v5q4SyAUFPQIVpA0;~XayxQsl%Syeb35_KUQHWGsBa9`Nm2p}T6ZZFc0J%U>zhU#Ke31d6_xsI;1x`U2TCk2H)4q<Wr*f4Egz*@%4TxQJVL{jt35ehnt-y%lMfoFUs3B}AaDXgZ?6x8iQ>NFKLq*KVvTpY9D(<E*&^&JMf(OEBix!xa}5%}%edEvJS1m`H!S~#F%nz@m)Q&{8LL#J%W&ns5u?lI_if3k6dM+}@rJT!7HN|XIP9e}gg(+BDzA#rPY4jMq7ol#$2VOAM=G#R7=><kS`k?|Ud`LG(#E44N58hx)X4Q#rlD6cMHs_R^MxxL^1ZpB}3>f?6~i)|)!+PD0v2!p*FgTfXy6}cSt0iWfBW~&G>NwTB3+AHSl0N*CyFKM@=O)Wv;Qie3bpcW14?pkERC_}m)1Jp$5Jhg*N`CT7>lpQ?oIMD-!;|@ZLu?w_oJ>$>Cvaq=4k&%4Wq9_;7f3ReD#`D#La`oI)vR*3t|K%M1$6XpIpQ;RbI=*$kX8)Eh-Nv~O=HhdDC8;NDb*fjC3WLuT=fNxjjXC(5ZC0nK8mCnwO~{(x$SIN$)9hTAj{{9$w*WT}_;j4N(sjG8T!voa?pHjf9slqDA=^X+^eK^fqU&M4HIr3Qv3KXK^fjTJ*Y4)nEv8`P9@BE9U=&y&9@(D`5tlckHfuEbBO?8Z*s{35J1rl~ds|IRU*Na;neJu7!Y_}Dl}#{iiDPd>T(e=-D655mO~b-EA2&u@(;>_L1lh74^^H?c?0e-}J_gCMz;#QusXj7YZ}I)FZ;pyIv!>O+t6DHwvZ1$}ii5;!vp_^#HiXoNi3>)yzn)QdYKyA;eQT))2(%UtEwi`CImish{lRr3$6%*F&qem-0%!OUb*I$X65TcPz8@D&n5mo)=d49-(kMfD4@=+gVpiIk5><*2_9sD=-+Cj5uSgC<gE)LrR((-=2v=mzP#+4_edc~K<YR>2_a|9;%s%eCa(Vh;abtL&(_sBq;{$_d4OzzwyMFzkjf9tsrZhIY+N<L7a>)%j>V7l6!z^l(iT-pvu5Vl8ykN8$-Nb#H5x<<_&&;>OunykURN6L^_Gg-2QSfFYq{k(`V~dNie9o>DqgK9b!eCa~p&RpRV9dy+y!1hgv{~%sd~dv&T^I{Y6nrFE-bj8{t@Sa+HcP!7`MpN1{AUucWgd&?_03#iA{k%A?w8$D`Sprfsv6~%^nrM$7<gVF-R8!NO>gZ-L(J{Q|LX*u#KZprFNThC')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_quotation(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
