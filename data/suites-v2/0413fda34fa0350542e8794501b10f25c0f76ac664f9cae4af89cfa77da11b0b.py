
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import divisor as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UF)lNe}6h&_-R$Pia;_gt~Aq01KO}MXo1%HSX_d))F9ukr>vtCY<mA&`unYq*Gspoms!Dt}%V=`sL$Hv${Nt2PNNk~Re5#K}to{7`sLr9i(t;WWgc9}Jhbs5Q;thgHgU6Knmd5aNS^C~1&lNTY{wQK@<oef#Xay*N}+V>v%ZVE}zu1|5LYt0s1+d{159cY%_WU~v+5;{N0>S3)}gsTCh(akY+XxJnpMU!UHgfv-@VRf!Wa*YtH;XZa+4Ocz-96&P%GV8A8KjM7mMboEA3)ZSa&V&0knO2-?Hu@YQxzct0eL82uT9X6U5l97I$-Vm~OfLF_-5mc`T-II8pkW-=`ogJ}W34hF`epk!?pppg$PbcBan2>^6NPI6FXbAVJS68M`BMISinOK;cTs@7Pa=5;$#>G{T$3x@U@=@5?*E*bcKiH=+6^<%X9}7wXpY?*H2u(wVDICe`?|Z~>Vc~lE_o96eRYCFkaGgk4%aC5J^<2z&V5K8l#wLl7iWV$JO')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_divisor(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
