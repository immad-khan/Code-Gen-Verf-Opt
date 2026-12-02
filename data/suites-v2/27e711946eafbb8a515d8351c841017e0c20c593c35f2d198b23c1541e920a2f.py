
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import move_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}>n+fExt6pF!wfKsVS+lNXWlr$A;x?&6l+%zpDrNWW?5Gg;fE{l!o>_na=X#Fwyu;fqr)H9cz``!#vm_43znKNh3Z6;s-U0GS#Tl=yKpT&<uJR=_ye0Y$Pn|?o=&XeR|e}6xlk{cSQmq5VqfaIuR8UsVW&j|l6Bz<%CF-a%MoZ{Z$8Kuel@hs7k#S9=7$1lT-VoYx4xc4E>ruZNu_>d+E1~snJ3B^a31Ro2S69XwD%m`(gu<1)8Nipu>1AK`4_y`}X6@I@+W;3#jMmdTn3A(1JcM_o?x{WCslX;3rin3{fFwGFTLT}>qCZ6Zd5grVBQGh$d>##<>6U^8P9X_wjH{hdG+QPkq!~W6n$zb1v75<rA^xYKJquCsGhyEdH7GI|nr39rn@5f-zrgTc~%W6~1YHZ=N2bpV(u~-8RK2+<~K(TVY>J{_#dLqSCuH_OrGHr>EIdN=l3}ghRqn_s4l;}u93fH-fZ>bp7+*3|f=g2OVdrG$E8?eGCr^Q#zuM1)8kxf0GGdmYwHUDS3&;z8Sv@f7M`XbBY;Gd<Th>qf`=D#(pLQ=i3KX32&75uuB)503BmUCOKh;Us)pCyu<V9|RH=u@5Qv;Z%b*59$5BtL4lTO_Woo0)pPJ!|dPD`f~+%(2(i(&yJC*tCvUOPp~{pc*c~KK8ygDN7B^(-ov}FWUKt9f>}3xpS0e{vDdhgXh6$|5U|tbvWNOtL3>|8nhLwUk4A1ZMQ0O7h+5y<s!UV;qK*!pfw9~`B;XFoUHUDAR|^nWK#8sIEh3%5`XjDGo0W;6~g89S))+Ru-5;{U4IrVMlP94<y5210-+(@O<W`qAJoiug}=BSP$0~6wW|b66hOGaGlrgj0B*`G37Lz59Ku=yI2Jxwav%$UoZOP%0W~kgXhmgtNakf}2C1kl3&}j3Km4fdFsEB|VnFCd-tR1Fa8g@gG|Ks)YZ6QTcPf&!L`I`JNxl9~$zs$=ctMBAmFaY{AY-vcGwlm6eG`Q`@-h!?$6o5kr(D|dsUTmRy4>~2fV;Y%5!QLyhK_NR8~*js%y17SVDWW}kng$?f42NBh6M(*voE5_O@?uM(eu}Ecn`fGNV&gm@bfC3|6x|p*9|osRH^v-E(*H+m&lMAWXR02=2I1Zvx*>fsj8#2D-jCN7#?DHB7upH<MXh&rp-=N!cjm>i4a>x!SDLov#RP!ba{2@JTj-gu0gHfgRZzh`dn1p0#dj=+)NF~jeE6<K=QP8d3*1j`Qq*UHQ_Sal(yT}ac>upwWD)Pt20)U+gY|a_oXzypJmv)q4BNDkM4BFY%z{`Fy>#kKLVkP4Hy7a^S@psjru<Mtl^V;{hy$;HLiZhLp2wes)sz({075%H*F*F)3ehHnV(2nnaB938yr~;eP%bkc|3mAJ#FK0DD?E=ODOX;RP*){aNKs!K;r49mH!(Gac*BLznn>>W-Xpf0yQxtqS>3t*Ce$r!~=gu$EkQ3WYMHSh5afe?9X@=$fziE5;7{?_g-T+U|OY70Fy=o`{uxn(21-$wtF$Exkp%^BWHOeU=iR}t(GsI3ea*X(;r4d_Z=%&J3saAi~I|_7l4+qejC35b;U=`erjKX0{0Zdk6T`Q>I&MYHU%x9nW0y+t5lPssGdl)b$`wq{zpbrLhb)WSAq>t`w9y_G3px!+X0(lO^x|O%T%W>V`|r|aa%0w%e23xQoiv<z@Iv~cMH&pif!{8>|fgV2Q2PLwCKVxu=+DXuK1um-|Rc`|8^9}<MV%<r)4S')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_move_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
