
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_sum_increasing_subseq as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZOHRZv3>`Y@v>kp6#HK=Gjl`ZCz#-TnkXZM+bAsH0aZzKOCXVftjbWNR$9Z;M+@8L7yWP|N<j#NIyR-2ZV7|aKVD?}>!N3&Xf`NI{Joy0T@@!uJ`j`MY0dj(86M&|}0-Aa-Ll_M|sSoh#Z^7Jwxd$_Xc>wcBeaykU{q=DOuET`iu;yTn!QivT0(W)rCQLb+;r+sv7VdYV;QKo2vhYgkaI{~+yE^9Ef69Abm-h&s*}D|JK6X4D2^i}VX9~WlTRqyly=b}B1ywhaDYhe{pst~CS=I5Y!>GTuz)fP+)72}*%6?=r%y$X+m<VCmfc}yANWfbbjs&zN0vz?G;IAh!ZWlb3-i>+hnbPYNaBoT+I)Apnk<N@-3#cpRov%8@sZB|aU9FvHb;nYtDB9HCGt^1TrnvWP@Z9Rs0~<P-+)bqozN7Fh1TRYdKnc*+PShwA`Qz!A6@Hd}uE*kQrwz_Cje?-`0O1w4UDV-eHN%zQ9Sc7a!Zx{ZW!+Y`fE3y_($y8snxFy{aLfTGeUAFz#mC;HbIkMQs}<g;+0b4(DR@S<1j?C_Eq&#-%YU}>8+f)6z)4>!do6{_E-t>;yE5;+vh?hGFLqn0xMjjC?KrsA5uQ>kMaPjn^jwec%B$O75peWHL|yLCd&M`AXz#%}8$5OkiJDIYpW1sAJl+-S#9?G6x#+0>O1Z@~Bf01oqptZ(rxfuW<qV53jM};!ZF{Qt6f{_Jrs}b{H_M25tz1YGH;>BR=~FeoJ~H|yGu*oBw^RJ7_@afH;mEV{8^%CaN3s6^_z$^4uO<')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_sum_increasing_subseq(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
