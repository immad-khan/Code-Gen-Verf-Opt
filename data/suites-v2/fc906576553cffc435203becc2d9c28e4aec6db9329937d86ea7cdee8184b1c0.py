
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_reverse_pairs as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#qTb83X5OpKKkDksX=giOK<Uc2$$!sAfo5&Yn8S}C+*zUHLnpuH&kt)ex1OiL6J^j(NkyWbKt(W|LH<?WSAm5+h-@gt#m=hn;$YZuo%RRIACG{CuZ42gjQF@5a7VP<_BCt6@NNG}D2*lPhp)@={HMfehGcTdlR;Q$imkA0|Y*&SJH2h7@lje$xClJpMn7yQ{klE`fPMCW*zP_Cpo54$(ZMHdccSX5B9E)j__$NV}=ZyUM*EjgI{0183c}kf>(>(VWc{{x^;(MUO-t*aX?*-cc-ll~Y(7-DMYr=3B@CUi+@=TgMp03uAna^s;N#J`|az;P}M&fAA2nf$emL_MrNx48u3&gR2&I*>yS_aGla%)AI6|R}J4w(gqSaEcAnv~NEPhb}S4WU3lLfCCbF*2?A6?R8b2P6eL2gC#!-EbWt-4qR+#1WgKmA4xp_dGb=_W>Y55XdV3D%dwSfZj_`nNkpBwE_!-VF(sjgYr=nff-^HD@hnh(-dUOfWv09VPw1AGLoa~cDo%wr2t=)WeI-TgR>5Y10%=dk&)NeSMcH+_~&#wfu|UgWx~gQ6M1c}W#Bj}UR1^nhJ9Hqnna&XAjnOnjYF9c4;0j4M4ZeGpvu23J~zpq6{tga+6nHzaJ=9!!=*tqwk+m&!0$me`}zTR9e`@fjy7Gr%aAkqI2YL0`2aybNc{67y>K~44zKz6EOgl~Yk-BN_)<Tl@9d$fB0FWFA=W&K<H%gXU$kw^@pmsnKL+)q6ZEq|wZpZu+i}lO+Gz&LEX%l6lRnh*Vvaig(7NV=+4wF)%Uui7v&iq@aY*qa3cx$7l*=Kgk#Mc5Sprw8dM3FrtBW$e%Ya^JQsH{>d)MC}wJgR*)CKPBp}K$^G($u#&-0NXg3-}wrI-x`rDd*9@2Xq4%6UnX0BIm)7E&;NA7<*EFpfz7<ZXimjib8`LxXJFPPCTFF4}FCcwA$(R$N9cuU_ctN{Or1u(g{ada9RBM{fxgARQov6_v3Wc3cmwh<&-6Wv*+ojYzA)D{Fhz_iA=X{FChB7OL*q-t+yk*?33if{A>L&wC{P=W&j}wR1N&T>Btpf-soF)pjX*?;&o-e{;y4VI;tz;NbvsyHQ9yRUx6kl5YEI-RuoVbi+J%^_}<I!%AAC`8Dijs;xJAfWEZSH_O>Mm#tULAJf*3h*hv;G8C-$N;b27wRE##Gh#WA+G<eLys$2G`RTWE?JlQT>Ex(xqaI!dXWj8hoFn0uNqPRLLRWV1%boIMy{@<-Qb5t9VBE2C^NjwtMm=`049A)m7mCE$lQ11zj&9^lv*|R7<t}9GodzbyZsk!GYZtJfSFhz(;**hHVoi3IKodH$+lq1-RQ;&&RpBBMv*m!tKjPL|u4DLZ(Y?Zd4+=$^vJ_wf1vF}-MA__pZstb8xto<oT<~@#$dOH$1K&fwAL=RZm?m4-a=lrYqj5wz5RJXWa;g_gB96P$FZ#mez=*|Vr?jQ+lNF=1vQ_@DpK-1M1&69`=D^U(`Lr7I#{H~eWvM7e%Ab4shQpq0)Zd3_0=qrAl69Q)j~a%f4F9Akn7USiCB@yF0kt?n>fBnFk5h;@ykmOE1!U(IXdtW&Bbpy8b8DFP7WTOL6w|)(M5$_G9(hY44iJ+658b?hw*')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_reverse_pairs(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
