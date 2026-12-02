
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_odd as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?ROK;mo5VlN-k}NrL?HE>^G%=e3MS?}q27RHIp5hV)a%meBJrd?XO0qH?x(=cJsm(v>sk84{K4b^=B|?_Fvoqg(^UbV3zTMi|dKP``;g5(f*MBdI3lXiC7pHb{cv%*UGFyqLTx4!_#IuXVb+!P}&lVZj^?$a?0sgpcyD4y9u#>7Nd7g+EIIGIsf6mTf@#fvCcz<<WtwnskcvoCi?sII8MFmg%qBbcawB_9aW|sSmuJ`4-*k;Z_F*ZB7-pYNP>Vv$Ef%ovx8V&>5k+;->*#;(hp-Z_k*k?KM|6U3eH8liYoX`LxV1XgT(72`oi~;@QMIB=6y@Z$sFi;-?2qtRD;5A^75^F>BD$$rH-pH}aQ*e<>+V1%R4WN-^_5ONYgA-9kI6cS{Z9_*sKvxNVdk|oZAdFHCjmKhU!Q&J?nuVeL64BKopGM=q*)>s#M8N3o$Hqq2p&4$LsHHM$n!1s5y&t&!84WFnE%%$A<43S}am${@?OdKdM8NTK{3mx_ko&$3O_^{uTAUk;7@DN3#e~$-el0(erel*KU?lOjKq;^GY~o#2jAZtM$~Z9J2uBhz#w}=wqC5+2DH14C-UmYyDH7g?pOD4j(YjN4($4Wm=h6iQkow8<Hp+iTsw6COYp>?GvVE-TC#{s2NSo%4gjgPd1+@=U-gbT~-}1BS@+^BL1|_e~UU``@ciJ)>Vm{HjKP!bWcLGHe<4F0QIuu;3O%O1tEkV7_Ehz$W$n8_9k6I&1@*X3xYIPp?Ib*iyYyL)fO!U&46nHl!3(`RPrYR7T#Gp|1ng-A$v_W|n9Iq+dKS<xZ;@uF_L;35mXpe8K+$l_w3nK8OEU+MARS*d|m$*iQ^v%0OU{m$m49{C-CFs}^5g%F1WFWrqer~<fA-(bP&;8{9s*70(;<Wnrc|`<5A01b!mC$YTCX3DHsiQI7Kcy8byQoZ(C!4gw!g2~DpF>0A&DJTX#N&3F?wGgCHaM=JsBSaA?SNOjC0wnDBrh*D>c+#4#>G{u+f;pD;D%i5oXtN6?SGE$2N92fs1nusM_CPmV92{?p@27mdY&rB|9=Qi8G!Cz+%u?4R9@WBD3g{>`JmP*lV<<DkKG}d8}-mwn5mIu{18dl62wl?#CxwHQ=^7Lo%(pffLdDXrWl{97}cDdq^<*ZL>sH~YH&_y7qPw0rAg`VL^W%f3(~N^rw@VKk3q-!!BFaKw~sCNp++PH-Hv5A*|`UbutWw%s1u<OeBHrPBpqdFVk_f_u#ti0V$i~WMHA)S@V>l#?cz9gqUF&(Lq-^P_zsEn1`(lLlDC6(Pre=GRle@O`BV)O^DepZ6OLrE8B+$x1?nHBOU?vHJO8$MLb^kcajTs()hbNtse*pl+Sn-_<nevq$o0rZ)mx3k+hi7w<dL4g<He^ZTRiB@t5@RHhd<Mouh-?3=zmCGm+r$?8_=-*P@!@Vpdvd9LFPwVk;cPYjS~;e$jp-s6Ge2fT#DY({r{IbMuFqE0PKkcOh1$xeZbxH`<;koH~@-gH!G(Z0-Ya!fto8fb<L2P&5?6emjf9O4vSbCY1nVE$Yn2dbEuUDpd+P!ruKs;>VRpAlL6%qIvL$f3r8_~&Wvi_*ve~dDCPgEKREmclEkvy')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_odd(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
