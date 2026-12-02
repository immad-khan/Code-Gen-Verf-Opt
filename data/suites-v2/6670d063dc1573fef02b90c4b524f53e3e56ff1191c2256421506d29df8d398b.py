
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_prime as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${UF$xjnu7{;eeDM2Vp70PA{l%*(mA`w*3XwrD`V&nwe5Hbl|dhx2!X!UAhOymL<dN=wf7`X^~!KF8r!vv!&E})cgY$APr!-0|~@B2Q>`+eVJGlpSwnOUFv&kndhiNt?&)BU+|h{_aMcY3upfKESHd_cw8nG9gA8fXY}*A!Wg*G;MYaU7?B49pdQGYS+(=LBkRkao*d)EQIsU^yht;xXlHhU+e!vmLnZMCX0wwD+~sI;9HMZ?KFjOVW=-3rO1s)B)6v?Axa5rI2=0Yjz7*VnCOGE+Xwcq-{lQ2kH;e`5O6hx`|{EEFCzNet2mDI>0_nY~n7|+n{h73K7&EVP~s2&2F6L9@MMA@*TTAi`oh}zXAE8nqe-b=zLnyPo10mm;K~eI9@6`HE)MY3g{Pfz8;xw@=TvgYl3pzReTAoTIg&ZVUBp1x8TH#>TZgF3`KSjs!l{}Vbm_Dck2iAwt)_m#mYs5CGWkF-t7vUWIClD>TowJ(b*42yYS#g$^>5&IzQsZg?Qu8`5tHq=()PK`rvF9wGWtEhI%d1)&m^_x`MO$1eOML4kFPzbY4d73!D|>)-0ly#h0cOUN+FV2J{SQs$pM{`**v5ZasPGxiz_9O`t>^&10)GKqv5e!Y-2cj}46K2J$*l&&!%e{|Me}2+1?>kVe)FHdcnczktGZ)Lx?21NBP7`?8un-Usl#>BhY{1D$E;99L%hD&~eU_ZcZ)<<VaR2vPq')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_prime(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
