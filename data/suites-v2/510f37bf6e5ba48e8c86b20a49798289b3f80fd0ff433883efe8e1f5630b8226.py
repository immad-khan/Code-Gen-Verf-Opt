
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import larg_nnum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~di&2HN;3{IUkY0?@&oFAabdf%=)?;Py70XZ#)?Xb&s%<J|E4D1~`(}u)QCM8lfQWR`rOCKeQ`uNkgzmv)2)AX%q{+yp0Q7=JkL3{>r1o5L0mnn#Q`1%pV7ZBe-{07kifVcp_W!8w}HSVP#7?%e(>gw4X#3P7>1FB)%`GMeeZy(&?QPjZO^R%zVgTt5l4jz{vR`3-t>K3iF989WP1GTt2nAR%XgQ!4kKy0sZrw*;fxUAi$&X)d#A3p*7iTmUq&)v%EpCG<B;?KYL_xDz9{T1H6I6-GFz1q^Px>Jh_esZhs-tP6gd!*oTT!f@(?OY1EyA5QShV*C@a$(u{-i_-VoiS(>yc{3AvMe9oc79xuar9!Y{iKx#;vlttMl_&B#`Ry^6?Z%Ri#+EH?AF(AcOn>kzH?taP$BKWKO3MEw?QpA;Ba)18_OzneiV?Q(&CouC3;B3Xy9&E7QgDOYVzL7&tSHTRLO)eH1gKZ9E}M~7BK{|)mTTC>0<EgJd3$lJA-nroo*}1QL5e^6yR1|)8QeD?RlUeh~>vG)13|S1DYfZpxJ?$+r|UwBkJjRY<`cYQ(Ae+;3*Q3*tMHSO=QjShU6d{zZ}M5S2MO_DcpM(Nh`#2&&y{69;f+il*dgzT+q`m=wKmEir~8(7YO2xmb$d3zvFe8SiXPHL_1(YrKnBF+U694BS#%CF8qoVy!hmHdR1XCtL#v)AQn7Mn@Ng?M~z1BkJhn~!U9fBCc;`=16>Z`8(n6o2&GwQXa`-~TSPaRm3U~4cVIN&86B828dzRzs0N9F7}Ij#8w#$=1f~=ts383dW|Mws!qxpY*aR0(m0VI>jKY=&s>^U>rsO|p4G1n4UvJ5*7wsyoH;mi;XpNq+lT_1N)6Iy}X1{;1^xALK{Zg=KaQ%gHAx=mNt{2KY@iy8!2_%d!(i*hjLJFxZpki*HnRJN`$Ru4%@QyYyy2dzeoa<y@Zz+}m-}}d}ej@=tzV;S4rAjzHB@8rkOR0asrw^0s)_!M&Sb1h5VMXCVQ#0oBEBrm5ju&YS`QQOXb2(-~b#Ya7(N{CHYEBYZChKN3l`><PHRfvjE!grF!ma57tfFQSQjuBIEMl);=udE-5kE#TA`y!`Q;XcZD?vL--o~fqr+JjsgBH#nJ4YtF356Bf&CUuUH3&I~Hqk^6jn>h5;8-)Ki*%_pe;LdAnI%)Q1{HC4QSg4G9ek~lON}=|@va0;fhmmO6s8J_{wE@lr|SB+CEY`kBA+Foc#5$mXnCoCf{qaq9UGtZ@B0wKhpoSH`M`g4gX6p')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_larg_nnum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
