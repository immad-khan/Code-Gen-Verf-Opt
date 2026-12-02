
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_first_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DUxsDt~w5zLob{Lx(b01ok!~vVzk!`d>XpsO332j7!%o@Y4Z@YaTfQXRz2j@WMlxQRVfo<|phnrdiOkJ<ep6RYWrbm#}dsAJ<tM{tjRW;d@AP6>bh6spr0`iy?YosE~BZ3b|F(L(?72BeDl!v751==ztpHkZV7{Nwr%Rzdae3+0Aq+LE_eMqB};3@qS>wQ8oPRg6dqJKINlhIGEKC|XSF(#)j3-zuO`ia$2n#r0er8@Ny9hH;Inv<cEP>jzo4465EGJ2>EjAuwFYK_t9z!?lI#}pJ#1ljE88q9uNV7bIzB*mB%fxR+|#~Ie9O+d7CQuY&;#C}q)tpg43kYdA<PsoW+pfCt1Ty^^H{BexI5}l9bWTQ=i-BT3KC?`u?<b$+QcCaMF7_Z7Kuf%H2Cax0$q$IF$Olqj)#ui=Xku-<bw8Lx>>S-+8*-|VFivW{6E9Q<tQKqk2YpHWU9(&0K<NO%=nPD4%jRlsUAjL}-p%LdmRwO8uP)c6r;6S45C%$zu2Z59}ZOK%Gr{L#lLg&k(cm4_~UbV=MO{IWneS&m}YX_UFNY+wF9NAJ~gUB7Dsl!P0p-gj+1Vo5h47CHLHiFuTbN}emByuiwtwV=IBSWIDT_^2~sX0wiX1eaAQp_SDN=1A~h;I|8XJBpT#ANLI`(noYHB!7ziZ|#y`J19o{+6|<(I(>3<1FA(XKY4ne<H?S#7q!k$`jGG%z&*vk;+M>2yAg2qFqv4pes2<-y{rP<nUV#zvFO^!+j1fad?@-D;!?s@EV8LIlRH)O%88ym~wcV!#f<_<?tSd_c?sP;X}HxL-fep%&ppX=h3e?qoLbJTHluZffhUr&1<yHc3BU@tD~+R*fGM4w#v?;>Wg>}qHn^u2NX56l+{qZ=@+CRYA*efaquhXbKY}e%d23kJSBM4o~gv`crf!l6vpLHaGCPfFfI<?w3fatYBV!qRTQvWP~E7a`sxdJJGX8vt%$sR0<;((&pTD9+Np_FSi6*r&~@`Ib3gTBXhXRuP3p$6TsbV45L-or>BT^5nLQX{AFxY+T?Xt5U{?XV2H17LZUA-@uv>tofZYb{4q$fyy9d~Pz#ahh5U@vpJqGLvVBf=@`$2FTxNxkQ0ECa?N?EL^2jrD<)L0u<wTiY`h#Sm)PAmc=H9gdgrPK*Pzb#Z+l{BD#Z$mRsRXw)o9jvM!toLcbbn(2^IvagK^1n>pAEKw~JAWkjy<q#t-TOWDeWlpT)n3%cI1&n}zUh!!z0J_xTibZ+H$#!P5Q$mI&AvEEW+HoO)b!YQT#yIA+NYWkjh!NHz%>igBT{!{eL!;(^oGiBBj~4wsaE74r#ew>-L1Or%UhpxXw8f@c?HUzs-AJGoW@b@L@Q|=Ok=d?;qLB#Fiz9oL3o+5^RU<K1c7E&ySeqKy1z^-T!sTK@7|SflP><)Vs_mygbh>J+jnej1#7)gzegUDHKIOj=rB!@NzFF@f;cQxh4YmjDj^TA)7MODxEJ?Gh0myv<)M{WV2K_k54zV?QJLnkwxotMT~8$5%>Ac#?h3QrHZOu#-7c7*6Sr&df4pW<L%Gzipv}IjR3BJ%79O<yo^f4Yzqa6EN1;iF%<R?C>)DPsyxdMNbsf5S7G?O^pK8Wx#Z9G1x+rh;DB}ZBlzq-8d|5|JS6%6Mg2-~MjbKC?=QdLIW(s^IZ(*=;>7ri07@wB>q=B@|-<H&M{;nYc%=OUEh}_3wl;S3598K!o{a~d6B9Us^(n|06r}0Ee+3{zMhHh#-G)tA{Wdr#z2<9iHMKmw7?@g!U`{wzZ*^7>;SqZ0qFw=(8VpKN~OSd;&+~9k?R$;`<Z&~v?r~Aua*HfN~`pmvqv;OX9{j*0iP)eNI%!3MCE}^C8=oFgkC*a(dO-of6OQoO}Nt<zB2r)bW^+rHWPk-w6fAOUN>xB!*mqZtS@P5?6P7c_~w*TQ9?d)uCn|`jZi`$gr$gYP5)4x90fA+_(pBzkof41@QFQc7<>DLDrKAN8WaBKScApG;6pSBLBpFaNi$CJ-bZ%t1;eQ)pS-=A&S;jIxId&aY>cExNZO{iFZp1EI->Q3;&E3JP47-KHS')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_first_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
