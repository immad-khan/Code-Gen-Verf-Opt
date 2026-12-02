
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import factorize as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$`U2IfU5Wc&2x7{wKO}E$uY7t!d>5o)_23sVg8fge%OVC)esidifp433HJm`Z6SZFDQV655)Ln2YAZ6P39jnRfE4`4{28e(FhKz#A|6J9U|QR>dz-Z?Y(-V$C;H)rO|?>9fU6Yp7;Rc=p&vVU|qd!*r427aw~uOo0BcCRHZ1~gmHBtxzHSOb?XW;FGAewGH(GkJ8x-GjK)c-TtkNG{1L`CFTW)L<^1kcN{~Vu%Z`b(GTziH7eIoc6FkB087bXJu_m$NeFDfP<8DQl{qf>qWvYJ&UXTHEWX-MvvfxI7rs3mK(+ZR+9SASUT5}LX|AY9uoyT(e0CU>8Rk+Mer*H)D4%ThBXv%!$-<=In$UaBiGBgAz^qI_2<)ofIKr2xL{>RT%^v1qme%;kR_1hv_~Z^#f_~bRh9fn8)3wl$i30~1A_14QY938%8p(PgtjD$=#(v#fdu^s7c&RM<Vs~p*JkubHvr$f5VLThCE|S_ux4s02(?`8JzEqCXw(}x!&yL0?o28W9;?0H>LfUW%AV!2A`xFzsu1%>6~jB*H4+as{#VE_%ms#^`av|W0hYcO48JZ7$gyZJOD)kv1VHjFe_Iug7g+xGCCYbdYHE)Yhb=q~-8&M~z$zm!K%n#ooNM3FvpJ4wV3m6AyG|px`kBJ%Y`(;w48DJ94RaUcH~Q|U#PB-MdaE;YmN`zVj&|tP$L1Qz*QTb{Ig-;%@*nW<dRuZ?-n7~luJ$uf8-x+r)zqEMh33&a;GQj5)sgyPW64vNzx;fKj~-1rhItwfgjM|*f?in2D)AoVBqmw&T(M3<Aa1%Jm^X5C4uG3c$%@s9<^IMt#@YoLHqIeKZ!KeZ0unf5Ss|LY!f}`RnyIqf8m{6fYqIXw1;nHn0v9NzdISy6{!~kgn84=)a4jlhGgS>mf>i8<yguk;rMaMzPkWMj%}Hv6AOv$lRYze+TxLOOr=YZR6E|7@;uQmEqa|8{f2!`G`b#2`PTn?;R|QDt5mKG>7^m^RpX<Uz`wtLkrYpLi`m;Gi(rd`2y<Vtab)w=yPKpkM?rD&?Ift3EUltqI{>{`WQmIZ6wmr!~^ZOPK8tYyo>$-S6b1X4|d81UPLAojPp5JcIBHC4GI3CRy@Wpu$t92~ZTS@a)E<Hh0!vwtZ?^@&BFrgk})Zp5#PA_2&RFm|hOnN3}i3uSvR40Arn~a_>X`+5sN|}6H(W{Au=nxyp5-F40f>St6zvwze*Fwu~0`Lr*=dA_qyN`LS&%ruCu~wtdJI2n(B}jXm2_tt+T$0t52vpWC52_D44+3^ABp=`LN|kL)`vPo0(@uEH;}Fv<S19#jN%r{VIP;|laAQz;?1wiEWZtIwML*9sG}}a54!zsp4SKQqW-b%F8y<VS$Gs47-9HeLMjtT)8QJhs?<|SLjL3hXXUHni8VHRL(DE45eh_9)&}fmHxY}j2N0U&6xssLehXtWKfUi5u9$kk=wu^k-3U{-{qtd&ZPREiN-MFY_w#lfv3*MRH9UK~}AX*Q&W3n`I#+LFAI?<c)qYBr6<o2JUB=L|O&bTF&Zeo6&6jRcf#sffDy1q~<?>4E^w}3;(zmJogw+IKuCN!rL%4ScY2fR0&NW}s?@q7~?jvAX<jmclq$DPc#`W6<T(JNuY+DqFf4R%bh>f^bs0+0uMd8)<>tV>kV9(sY5qI#Sv#LSTBIS=f+oY=|6jg<P9(dHbZ<P6pOMXuyYQj(yUe6*7>{6ljV#SbGqU%q4p@f{a-sy7a_$MTKR<(6o*!<Hvm2aNS9WJ6qFT>YMA`d5l5;FpdniZX@~N?Jm?u?1K=>KW?^+U(JdwZO1#9?R-iqA@$ocEf>M!*CeV9x!Jejm5lwt&j~4+vnO38N=7|UkPSu{sgG0BtyswOKeL1HLC)Yc~*C{3-`Sm-lSFqU=r);Vl(3^2QEV^ZDZe$HAKS}*gxjU>I7Rl<rkx>-(FloUR7EC{ZCA4^FN0h{JH{kcs6VNocSLxB0ci')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_factorize(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
