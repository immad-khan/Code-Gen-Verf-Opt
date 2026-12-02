
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import reverse_words as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$F%W6|Wv^Gs2F-hCBHP*Dvh^?YhH5MsV#D!H66j5Bba5LA0wlOAUXd4|jA|i<3LR^Z72;#yY(m%<{dEJ?FX6{XD!MSthyx;k^H#9VKHuLX@ICydQ)!ufeO?Fvli_sV2u0M!|-;VJLO?p5{i?+A+=~jam;x8iM7Av>YuJ6z`c|qGeC;lV)9>4z`Vp(z6>k)$PJVOYE^hUZJR%baxL|Go94AY1eA(x!sBFV(T6}^2a5(@qZKMJlEX-<;V43Ep^T;tQ~FhGT3DP|0XAsC21DVRb{lJ%G-1o>R(o8tA8vBvsethc-M)25f9QN+r~>5@B}hoG#YVHN1-m4RX<AMH=|nJ9idwuvo4=0)ryJ`p+yN0agbx>~f-e(1<a<Vdn_waH24l!7&O3hFasGD>HTQL5<Vp*$;*<{*(xD{|C`I|Ie#fd_^0_S+&Hb6HAYnwE5+wVyp#A7#M0^HAJ50X$SR>otA?TwFx^W_VKgdgCz_y9iaOqHqPFBm4w*q(;MG<O{LV;s`@A>xBXbuj~soj&Wof;E9~pCX@a~k4Y+7a93b;jSHv-uS4)Cja2*FK)@zdnAae1+OP%jy^aLX4%57DKwn?RG57RO?j#l1NpSwxKxu-65(%86L5}o>@3+`ZsAK{8m)(MIc|q)Ky91w!&S+)fU1(v+s134&PugCj!IqPHfIhqjSrxjdzvqn~6cG0h&6YiY)FULAZ8NbXr+ke)f*2EuQA0Mz$B<bi&QM3~vb&rBMXh78MTs|ofZzE%%5sO)a#=hTr;}Ch2~=-2x%z?}H43k!KPJ`ZaIhn&SUrUrobDbRYBn7UX43)6<Ek+<&EI?}0BKA^XBkachx05RPs;)=Fg}<xRa9vqzGb)W&4qzoJ<jK4SJ!AyNFF6wR+mnHh8D9;)__5fI|o5CiWdwsJvmU-hytj~^4<0tqv@ATR2RCLbVa?iAUq?`SsUuG+;0%XEr~DMZq;`(%!cDAig+oCNZLA)rLt`?hW1sV^&SE=DLe4TL8PpH32nLRY_ayIwgJz=HEW@INT9$hq20ZLxV30QBi7h!G_KQ{Nt0^H6?{)@D16MY;2BsNi?na;Eu_^Rti0YV?y_d(cmw@CW%@p~NN-VmHY4^9&t)Ce_s|g=cx)a%MucBFd`$dxqHb1%4^Y2(zdv+4aqK>N#nBB@+8>uybvP)__3l2dO6}fHP)s?jJf$9=Q-@!3mX4&SmdULJ50E^q@+}J1iqB|o3Y^Zqq;CCGJAhA_k8tll9<GjNcbxMe-tu?>>d`OhP3o_vJcLwe3hA{R{Hn^?Z&!6INxacdEt$A{S&D<uBr?nNj7p5P&Y)?;%V+>OBG6K$N$e}?`!aCf(7uRP$?xzfyYsM3pR*rmpy-a<6fO5BT9CmuJh)W!d|%Zc1F9zYWiTvM{e|>YK48D0K1)aky?eqmt0cm`WGlr<4fczC((l+_(PnK!`SFj`<v;4nT80')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_reverse_words(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
