
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJ%}*0S6ffQGwiKfTV?3GQM@aBsGzQP*t4e^9z#<hiX4r0)0<Cc^62_Qt^FL5RqTymRUWi`2m{1R1^(=Vxz{%)AqX%(jw)-)&Z?{vtytcdZ-n{pFAHSLIEhZ9)US%&yKIT$HVAZlsvx>DlHmX`CR_B+Iv4qvtg>ucrsrls<GoKGC?6*-tf9@+(uxDu^_+_r$m=E1kNKggEHcS2^m5ALoWOtBHNC?W1MJD)1f~p!}oC%yF4xv214|@g}*ac09%EZYkw0jq{J0e^82DI?vM$pkZ3GbP|X&SOagF<0*N;40d_#7XgN*7D7X4vte&CyE4>5=g%TqxQ??%OH+x}Mh^!M#)5;Be;JYHi9GuT0_g#l_m#Xunac91g1_LJ(Abq+lsS(SyM9(Wm1UN2?|IP?U&dL6$tALM4q*prjREwF_{fNt*edgY2b=y$F*u3ld!n7Qj(f04!5{6=-2M;|G#V_JJror<^dAL32`cUTO%?{ep=FiX~9(O-e?MNR+#nWS_^DEf)Gsb;Gl^-kmykRvpV(8-FKH_k6mNvyOCM=zZUJxo)k0dGexCI#Zv^c+rz=ItbvTQN-DMcbA6r`Qe$u4QJ!PdnP>-dMu`j9fY){9=A&Z$*~%8QyIC32ZB|cfBU?=*-fHN|9o)r;Lncr>cdvwtw#g(Ff;<gxw{D1YOR{}Uj4VBu%iJ?8dKSG8+Q;~yk-lJ9;~r8K`>RYOaQGSWnOk#1`4c6%Q>D#5v7B|>}mxo<$jE_Bg56onmuxL;RenOkJ`pc9?gbAimAgaYv@?Q;fFWYm}1aFV17&Rxq^Zf51`&T=mrEspOTxHUIEe;!|BTM#6V$ru+dKxNN+>>%h$_5J`>D&m}0Vf$jWyYN1Y^r1c*~v@nVy!k0>NX-ioa#QFMiq%n+f6Cx0?~K;(Khj@N!o=d6ogFFib;$mOi{XUY8Lo8LRu<Bu=Df8N&X)^=`gdg%5{-B)+vYn34F5<rkpNynWC;2i*sOc<>w9stOIp_WVpj-$Z2RQ2ls9wzu0pGzdnl;DVL@Js~RWQi#MI5;@iFC^$WIA8uoe&owfiPX!lsRSsRZW2e)?icBW9wWC%&|;%FFa1LcV}5Apa)uh;nqQ;DaqgxrN)0+@@?GTIUT2+YnVPPx5gIW1?=MwW#wY9|R&+E9lNveb1Uz#mp}(lT#WIbkRjgUUg;@dAB1elf&!<YQGoxmilB4eg?_Vfuvc&I<2LU09s)?YRqee1VE?g&v(6uRpz)qwg`=3HHm!&v1OWr&A6DNdBPC_@;*qPL9Ftzl50!ezT!;RF(9p->eyeSmBQ3RIbP9(%2^EZPM90zhW9)G_Llzc1ylSE(C!`zm!?5aR+z!f&;i1H8i0eGz')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
