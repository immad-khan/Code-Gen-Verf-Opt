
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_uppercase as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o@%Wl&^6fNSBLR(r;p;Ukbw62;`o@G%$LQIW=S}20VfOu7kQmZzQ7{w8Y01^vUd;%+0`~jc9f-Ot<4OXle*JFF$o=Kb(v1zKY@16U;XYTmd(}973;`U$L;7@y^27=aW|8BEXed(9ImSx`yT>pO19<7DzO}Of{;7U-6DGs~>t(t4Qj@PiAX2WVV!TPe_9(@H@!$r8(YOedq`$zBjUd^gF)pE@RjrFEu`t?<(v0k-3zfozA!>3NQ=7vxFdbkdkW8$9!&7JTk;Z*=j<~6Hyom@R^yI#duGmZx{)!F)kqU{8BrByb(xyD9&$n}D1-3eM=V<VwBLQ@1d$?zsgK+%lEG)54<v=hFBJ>45hhNNQz90f}y@zX(*t5v}SoYg5L1tQT=U~eLYX)%0<<A*%y(PrGI=Td=4{<`9wQ_zewvVhSLrV1(RG@?a26?Md$4v9Ln{1r&6pq(&=CtMHb%f|B}!5!_<g$WlhmuDIbg@u6CX-aYQD-@^zxeyG-B6q@9xPkjPTXhvB1kxOeb;5Nc#9NJ{%{IDna->_ft5>?!7t?MZqg}F%FHGz1Vp*6uQ=#Hq)j2^moXSMU!|te>vQ-vXyec~<=>$~WL#-r|C1Efxvv#~^Mtv}-+G6Vzmy==*Of?k-qfTQ|rdigDY*|zvBwWh|^(dfJEznvnE15{Cz8}KP$Zti7<|>;?ir-tkI+~loBWIr=6_t9Rm>EU#7`mhwg@9wb{kUX`(H-y-G<8CNiT2EPReCovw?;Pc8paV9H#%-}T&q11Cl*aT?6|tqT~e#s)7d58(2(>`g^u}^+N=Ytp_2Xi^~p%F(@c9}GK*USaQwpQOSdRF)5z$|%R`u$X_JC{0_8LsfiH9N=)CPN<%7_7MLn7{#4)Zr@aDODlNrJ38y!otTNF%`4f_;Z^Qd#H9GyhYkRTwn(*G$hsHjouRZ-;`7FFUsLX0pMO-vnS7$6S$=ju%e^s5W4DB%qw7lij#eJ}kolPTQ^Ogh3c97#1irR%6lr=I%KA&yke?3@tiDFL+32#&7+(2eas)|MGQI(6od2bTz%-&$zq-z~^`SmtWl{50!04S?SCaGZh9BDx=Kyuiy}Z)Po23DOd85SW`Dv*_sx<X2+A?R!}*&lUHIl$*dq2<gMlUPRdl>PXv7Oq`@;J)xeVsAsjvt84IYZV0xQ$Ex0)t9lKs%WU1yf!b2|{rTT)%UFw=Q*Tj;Rv*DuXKlhXJAKbe(>J{c%FN^fx`iVP*o_XOy{I{EzaWVuQ}f2<rjpEoqR`23jwAK$5Gv;ihsPlt7Q^5*eJiQw8Xj#_wxrWYfV#3U<Scp`Nh7&^<T!|FnPd1}F*_h!>2eNkV7MfE5dIy6F74a&w3ohJkR7zL{Qj<gb9{$$(3p}B@*PotS-gSc2mMKXel0(l`Qs|#r*du>mH{!1>3Uibwt=jH#R5>j8AL(MpO00iIUp}jY?doD>+`iQ0oCqkKr@9i3+~Myq3m5v87f;fW)OtnM*AXZfy@B}C$S#&U@DpP@=0OEP4<5xv%MVI0T$XZx9yWe*u;>Ju)ry`3A%iQJ_5vFPaU>hx}(RRk!`ehKz1pciV5<owBbJ)pz|_)D@1*!CY$&Cp)QI30=Ft#3;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_uppercase(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
