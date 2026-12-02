
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import power_base_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rjziSjx5Po-S+`UUKIXA)ONI)To7xa*WI}r;x6{3ZpR|!^vL42G6S+USY@ISDy_YbhLQ9&$h{1MU0DorYrRjX4w3wP%EhS_ho`EL1kcHTGN%)Hy)G{&q2+x7e>W7r_Lo5Q-NBZ4Nu5k;r_iCG{xqoV_Q*P^F}rfWIa(YXbawl!^t{++)}V@=Oe63S#>)D#^OyeIlqUC}ed?B(HhV@?U|5VZZ1M1LSAp-)an7#;ghgl>z#0^Jb@IvAZURVJy(ErDrW)1lDiXg;#5=~&)r2c2ZD^0>0f?gszGXJeftsT7#q@SoWGt15cMgMA&sKsbnWl8+KSul%-C5qPfwO5BlGXF#`uodN1jc#vx7ciBO1TA$M0(w@-By793CFxGwx&{&z_V(t~my%S>7xcDal(j5ILz+RTxV7~{xoEDbj#INeHKPYgxG(PO^;{c=E{z>S*Z;?$GaWun9fiC)U2Rw02Tk2wxe#ybUoI8n7H!uFN(vtK_NyNNj(^w!|bwRZ_n=}5J*{Y!uw(2YP(#^@w11k5PU#W_9CCJtcj%KNNo-+s6ltBBd=HXPL=pTWv>A?^uc8Zs2I+iwkiE&+7<*dPS$}OIXlFJFs3CnqN6q5v)B-@fth7op$;pGr$cULXzauOM>mi}*eC-hsDJNra5-(%+^v}(7s+<a?tl8bfh4m<dKfCItwY7E6Y2MPnxt6Xl^25M0@GT3=G{R(#84cjFh{YP})ZUF6!9i31|&da$swUUl(!?H4#*Cw6N)Ac6iW_X%l=aW*ER#xh7h`G7=hqxr}>MbN0i&ZBz9rzYk+$Y3j`!qfA=i0MfP~zau0HWO|{Rjra{TFW<EQhO%n=ounPGK*t2wcRgz*YIoVABY)o`Hd2$PVSEtp5X0t)*=')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_power_base_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
