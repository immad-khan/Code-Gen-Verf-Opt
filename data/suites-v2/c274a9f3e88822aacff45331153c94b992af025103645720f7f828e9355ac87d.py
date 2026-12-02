
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_even_pair as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}RWyKWOf(8RG5`*JeD4sk+45*|V{2#F?gM}Zp}3Rlq5Sb}DIeuZD4rl$o;BIOIVk7OYP=4Mv=n4Q_XJzL6V_jYFI{n)+!*y(hhcCT+$|K9bgLF2Fu!ww8vFu<<rR>Rza!kz*sh48yD>%*)AGejz27=%b&3uTbp(g6$|KxvOLL<)<9TxbLVni??lB<4*2U9Z>r9}LysS`7$cb9fOG*8A14yaA*OOKG{X==uPbzhQ}l|G?~so$(%^F5!&VF#7?sPcZAl><i4UVD<)P-(WTk&)B7mdR0VA)Iu3zqTUDWtV5vl8F)oJ(A4s4wM2f96`ZMuG3Ek)^SQnq?(`eaRHN7!<}*O41IuKsF>r5ej}DML{HO;0+?p|f-)8U=0p5wDh|u+lydv79iUh6~^Gb`=uuxCptp-a+=DrgvHs<NMV2z?B&5{iIZj*CL++x@gVTa9xsjy~t!I%e$)zm`y=)_3$(W#EDKAKrLqCOcZ;54lOV{b_oG}m5B1(d>Y8J@AX*%@wE*O;VUmLQP!H_-=%)GWj-8jYzy^WK<d7clf$jTkqZhyiC{lvZ(Ch3P(Hw7w#_vV>X5unhS_v+9sxJtKiHl;jMT=&-IdCq@@C85O{!3lcI#9?R08ABP9^EZ@cxB9=*C(Rb2GpgpVG)+x=~pG1L_+NCs#-$-iTp)#F!NYU{u4`Xt1Ioz^xBDnx_#>h!>`sCSV<WM;$Ryw2B`;G;OBNMa8JTxQf1w%i|RE`_k>eh%oi!n{vT+9VE)R%hRPwYD7W@w!?LL#}bvqS<jik;I;=fpgHj~O9XixcMH!!|AeIo9|Aue?2h?_~9^>2w+@P07%)b*p|fwHX(g8yDe$nNg357%813eSRe2)whn+q8T=x({)@(368~ZAW24+<I2zMU5yVB^sZ69Dw!Ph2IU%dH6W;6i5d`<3v|s($2|c}rhlnA;f3@h_M-SIlB~zGEW%0Z9~ipi3TFZ{IOH|6xSR@3!TV`ii%i%{S2Lbdq9hz$>OA4iYtgEq7s+l{ad^c{?wB{`J$B!sluk^Z+rxVnaK_uot>%OJ)?b4oUov$@ag8q&d2wBTmGiAGPsf>tSpITxGj_Xg(}qYt4GfqeO3I_qjt623jX7fIM@*_#Wpd?mJdvtZxjtmt_2nS9>uBuQ4^!?HIcp2!l#~VDG9_K3n}eBdaXrff)7O@tLTw>6IC+UKgm2Qt=2<713DZU*l`!L4<zg?s4l-YZhb7Yl)um|fLOr`o+)e^zOYb`)he^o69yVih#h(i&&N@=%XI)(ohTm-%iuGZ}D2=JCeJU%VgvmVl03p3S;5XJ68>W2NCTkK7HATGP>0;_O$csR9#~L|Tl-_uW$@aJc3?CU<fTex_r~L;iVBZb')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_even_pair(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
