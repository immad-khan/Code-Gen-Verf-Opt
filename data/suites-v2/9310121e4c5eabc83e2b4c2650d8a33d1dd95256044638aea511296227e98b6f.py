
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_even_and_even_index as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJ&2G~`5Z?GFPTka|C{mKPiZ~(Bhp2ku84w5wAug6U<q6<|I3P|u1ma0}hu*mDTaa1HGoGJayKtFq)-yZb%+BBT;iGfzMgFij{du!I5nloct2Ge#;GY6n0Xdw=%Yna!ogByp$R&_7AQ=$&dJG3$z$(X|SK~7Z*v^n4{49qRaygK5;~gN!W*`hw*zw_{3RX{mJOgqM<Wo57#ND|J$ceH0m5t6Q5kozI^Kj5H*s&R_TOn6DsO#+r$hIg1ZacQ~CF_J_!QmZjWJ}~~4AxTd*GW7Us9GUAGtM|9U9udD2mWgV0vGb%oVcuThnAh;1G46Z<CqV!LC(KU_>&7CDOwnRfw;KWIiyw6<XhAfSe_^Dmss0j&wo(PweDBkYLyV07uf|@67hA2m77?+8KKtIi`kCDbm+yI<IeG0T6@K`_as-&NoSa@Pa;J!6q@JT1&Zt7thrioObUf%eyRddqBdNd2W<C#F*|`a$|h0f8ru?aD)}=~=0x03Sd$SLH~y=$I!o`_z`p~s2Xcky2FoLz<vi*4Xpz;Gw&Z7!N43Rt*M!@ITnyxQ5w9~mBKkeu1EPu9G6(l8EIaAeGZ(js%(w8c01+-10c&MSiF>;#mq%*9Rh;%*Q=~YFF5FI|4b10LF4XfuG>66cx^~Wu--csk^IRFjsDTpeVag_oy~@C7wAAjMU7^GcU$fP}jZFMfjWL1Tr6(5}awv$2H7kS<{AV7Vu>#i{cCW%B?Soo5Vwr*$RvcsQ)NEvoMSBBEqoMd)J6bL{3SAj`)Y)+U4Y#*<c|N<cQD9{lU27FxTNJl)nT;2eYhs=difK-X6fQdG@r6Y{S;zr7@>{+0yL5HDUgQ1nDBK!CqOfe05)!hiIvZ|jU?3&p$zmN8DNdp;MF!rO_xfzuFzx<_LOXX}#yuW_HHR>xH|uvtFk_#@A;7#<F|><`3s+yNm`KmKdOXB(7JVYpY13~Dj5*47|Hlr8iYw98N4yVfHy*)^a!jZzyr;<cAv$Kup`@m@>2A@j#sRhF;v|_2?EYtH0$=P=Q{*DKkR|Y_PG`(mJsGTd@XQ^&=|g0CF$Ql#@%GV*apm>9ZAKBmT;Y#qD|ba(ZE+7){%)+D+ICQqIT@{Uy)0f5kvC520T5F3)pXqAFqq6JkxaUFlVMgb-ryZuy*Nnh6a>-Ts2wx|KcDKY=_C2D@IS}mVg?oeauDG|EFuf++B$k&TJLYxq^WHG4-Wcg%wPLYi82')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_even_and_even_index(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
