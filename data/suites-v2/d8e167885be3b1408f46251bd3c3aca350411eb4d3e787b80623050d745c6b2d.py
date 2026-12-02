
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import cummulative_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q5IgA`du;<%7@8a_r)@LK&L;_~95A2f`W8>$15)KeTAc$~=oQz~4XaXY<U=RW!L0|$B9vKiIKs-VOkP!ePCPPO^K#RZ`vH^2+b<fjJ&2-P)>~bW%bv0ex)m7E?^{qci2pLD~0slE20UR=bnSdjf0NjJ2FF%I-hYIWxA5Q6{6eh7)kcvrEkj}}EQGvJxAr)UUQkX=CFms#yI4BVNRZ<wn11flet>q$ve5H~FK}+Xh0r<)esjC3_I4K!m|7>h*u)p~r7T{9Y09c&uYL3;}j~D^!>+@k8m#~6OFl;%PBH0N${>69XBH0b_<(v=xQ5<UoLuj)jNzcIWTO{~f*vsLIF9w9IuI&K+7UAO`aMCwn*u&48Ub?hkt)vT=BXseq+L8iZR@oUyW{X8~MQ8YOnXp`j!?2Jz1GhM#_G=`(9pHHh?*Mo~!s58sO87c}K``tmm6Kj67`g((oK)OxFcT2$s6?Cs_(2#Rl_X&3>~R>LmNT9Q_!Sslmxzl1e+<J{d`Lg*Df<?Np<8Vv^uW%)uteCmKP;2<{Hv!8**7z6DXtmOu=k01fuy<88%*omY0YfI<2Fg-%idXA-gK>)ER5qDg5Mf(g8UdBN5Xwj<mT}%Zw7Xm42*5*OLKabo0Dx?Cmwm(+R5-txWDS5t}4_Z)CzWy(ld+-0US`L#|`*Uu`30(#+$CFJ0*S#x8Kg26UDFNBC=&RXNh>&{Q9)M=kzFIq^^h%n=6UoA!MbVHiZ)!42G4<v6F}``CVTXPnVHp+~+%Ki%Vnkc#ch<2~1a^?jDm)L#4Q2^mYmF19-oL;gs|a3ExSwo5<mVxrMTyE$#FaA2!MjRvL;h-K6q6m)K$<!reK0`s%f+p4Wy71Gvwvxs33zuBfmsdAUHkh*oWG+C7Mjn)w><^s-OTRESOhhOk5rNyOcS_>NQ{mU7mq%%12mlH30YiC6_#To?$z>Dzr%ZOAn}uE6G%W$z-2_j2nsl0yk}p=DJ9VxV<adjGWL&d#B7j}5ttKhtA#6~f1ZQHaCrM$)a@f^??dZAH?x;lArv;!LC>sf|COezMZJ2r;OdL`;@Wind3USUq~<;j>9JIUAUqCPK07Imq?&tZy8bSaCTmtTH!Lvc>hQZv^@#9XcYPn<m84Ea9J7-SeKsXmyrRT9}q)s9pe1R$_%TDHc?(r|A?ii`Nlsk=V}65y6E$hzOp3$Ds~Wcf7Eu%bFW1E19KHyhF@tqfIW#;bOj?8M?Gp{YiLFU65YoLmB1D@?n;B2m9LMyP-p9!|k9gw;x*ERwp%OBJ-9?m4(IsE{v)hvfrn{+PIFjio#?Z2r~8yG4I2S?14RD?c5*%V0(zON(sw@c-GSFh`MUlH>e50EBdDn9ktVuPe{c*u2h8OkHySJG|jePuMyLI4;tB)%-Gt{%*v;=B~15P38y=?&Jb77T-#3cs;YK9^{q&V9|(MxGn)Y7Ekv9?9laFPwCDmUd#f>bjx?|A!m=vsq?o?k_e+!Ntz%Z6^aElV(=?m1dJY+o`aEf9O?LFZ#F4gU$#OuWVV_!tIxF`!L}^y52q(ocx4K_!BaQU2&<rzM#b7q|*4A)(y4`Zwvn(uHrT3o`I|bZK|JBuB&*E13-KW%JHxWB2Y?5jQcK9v3o91l#6fvE-N6^gh?ABUhqz~Cs;9?^Eo|sNMl+8|&dVgtYP5G+A=@~1_>9XVHYZY1Jz@U!Ih}ThcoFH4*wxr6tr_R7%)wD?Oe%i)+r`l_As2GOh!I0f-S=axf=h1pIcEu7m{=C-s_2OZ-k@%$lY7bMNEt-pt8_>ky`;Kz7dGj$dJg>4`v)D`zSgRnB*nP++yo+#<n2yeL?fU<u#jW;E&}%rXX6s(J@@m=;mUEgol<U&lVT+yFxN)C1jfA*MiY8C$n^=opuo!FgCh4eF(=XzhApcQia-bL1?H<CX^vE=geBCJ4K0$Qj<qxN3xjn}cE%;k2jIA@L&3?3$TaoQ)ncre)I#yQ@9@>hQQ^da%{|h?_cu@')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_cummulative_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
