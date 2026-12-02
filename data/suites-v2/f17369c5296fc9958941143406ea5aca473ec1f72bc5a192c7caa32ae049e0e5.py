
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import big_diff as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZ%az+O40J?kxmqc{x&*&8k|xqX&T4lnP#0M$&zO+-5U`aC?I#f<e1`x(e_t+_AL;Yk*Uzu<YuU@ceJD#ROL?}H<>zBpdAv>K-Lb4?d2cuDbJ>+1!h8OA!|`q@OMYzFj%Nc273l4NetWzn@sEJ`cBQu!#(N*57AMKoDY?{NSI|^ja@QaYBbjPl=~>htQ_uoP3hwk_?3Y@+!C3rBHT9ghJZDB?K&l=$ml@Dw{O=K6>1`$XT~MJe=f9ExW#$?(TCI-YNEnt=qH(d)TuU!AHHLmz&+x)i?v!$!XG$Dsp=YvZ_K&`O1mq0Pl_awf9JOAO@b%RtDP_ggNC;apGx5g#UYg+UkDsVZ4?|K0R?Sr)PGKIDl+QG^?0I@gVHyNIrk;24^?TQ`r_?@IreVN9nxm^3Og((ZWD^$$7mf_Wc8Xf|9LUkrNmjub-FU09QYhM?k;?VFHXBDxPBg`|r0J%5+@i}=f3D#Op1as;r;C!iNTo#(_Z@p#v!GGFQURg4Yhgv<aSoCa!rO#cEgsOk{!p?$lWA+Mn>9Q%-R@Ki1riemIRZQjkkRG_`c6IFkS;3aT1|y2G|H05ltjv()*9g03pB3S_0)v92r4{f3xHHk1`xKa3`jZ(B~tYrg;Fs}rXjt%*9wl#P;16apjp$XQHE#bkw+5q*%uwkZ0tQ0m0q=J=$c+G*J##=FEw-$yC~u>4h?9MZ(7a}_c)!Xo*~hT9|>q;81cpn#Kyx4G_Z537xgshHcca8NV-`kV`HRupi!<;vVhj5&^JO=&*ko9*$^E3VQH%dSoNfJBqMro9dxVim>r~QH#bpRB(!^t=DV+yDu@1&IEn!*u+|!#J1;|g5O6JewP#Gy$az@^OMREg_#9}ynZAimUbr=w8HN-g@N|d(qBoIU?shcmy!yOk{bDsqXg2}Ps-|YBT*xYAvTRy(HPk%7cfpMKBz55a0Wt{IH2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_big_diff(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
