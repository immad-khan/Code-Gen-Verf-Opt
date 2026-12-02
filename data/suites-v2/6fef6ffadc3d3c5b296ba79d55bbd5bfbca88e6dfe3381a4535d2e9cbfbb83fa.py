
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_Monotonic as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RO-NKx6rP;XnF*61S`^_z$8w++7Pv`F#a?C!2_p@()OrmH>IhL*3ni5x3Wf+;1i6R^a}k6Jp**NWvY(A$AViQc%pzPg)@H!wJ$dJO=iHz3-n6+o@7;UuJ?DJqJKue437^jw^{?&9|G5;%51BG^C^ZN3XVM&E8Z*QEFH>T^44VJ>nHlD<q-i4=vS(=U(#K4-R)_7WnV>yC>DVY?mRlCf&0!A=&H~XY(-*x#+jyB8YBuz*%hRpjM@~2CJ$DADuEjeIJ>Hkj4gZN4`rMcBr*!0kp)t-#R%lFIWTx?oGX9F&AG^w1DynxZg_GN_3T#k3lenm|fe)k#)4ij=2dnzIVJcOG36|P(*xWly;lN$B5u^V+?Z6zXmiIW+cpr)PR_@^(6tt8uzS!@b!q^Qs_d_8SfV~WcAVz$Ehzk*ZvlCakrzhivER}>>4Dl;i|1kEXJ-c{@hjBvS;g!f=N?{974^JK*{PyV9-5SF=tH1_c>IyrSjRT4Cm6l9vlO8_wRIjS*l$Nsn!~+XJ1hI`EzcBX?*KhV+msTjuDX4NnL5R-b4Hg)pL28nJly3BOtTaor&0-9>AYyn|+v8mYy-RF^C1p+1V&p1$ygs`bS-4op>)2;JQPuu1@sgV|#)x$)`wY0p#RQ<HfGKr(WN9pMvWcF5s1O_!vWtSY1Qmp70T_c!3*JD_x_~<?WC3%s)3kW)OVl5No*m~zF|b_$J4ztTHdZ%1)d~gR!&N0ZyQ*7d(vNqQU<eZ6Uf5xAh?B_T5ZmZ&$c{F&9ags|fR5xqt8d1uXLH;(DPVGm=95%1Ys^hyz#KL~+qn&492L`}1*8Br_D<-P%U9jnPz4h6nnZR9z==Atl2|0Z2*U90!QU6{m2s&=kW^%lB_}g$iOsF8txPUIY~O0@DfxpZse$>$+1L3eicP&8oP#^d*i`z+%)V&UAc-x>UDUa61Vn@_<wh1&Vr4<n5(3V7etfiI=xis?Jm#D*zw`e**BhOG+g9|gkt}fe*Cx&ir~q$@TcC96-=A3jHRJY9VtN;2`zDz-P|%bG3=`oA8UCK?5ndJKWFebgJ2jAB@xO}7a&xX{wQ=dDXZ<DkNF)IX#zsgHDoWq8pNQnJSQ!>FR_=ad`{x>|4xk7V_KTD1o`Ew-5zs2_CAm&Jgc|ZhsP3<hHa#kNRHC2-Y*k#D39bf33NQ{OuvUTkpaQ*pS}OPy7x0uxV0Q}Hr8aKVc0WU3O>q_`>yCB2O31}hfT%g>avdsIBG*~k5`Rsk%RFFbS29oV%~*m2a9pLsVOPSXct@1~0f^5civ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_Monotonic(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
