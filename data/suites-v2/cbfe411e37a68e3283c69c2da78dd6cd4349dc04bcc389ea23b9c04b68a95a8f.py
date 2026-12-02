
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import occurance_substring as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SB-A)uS6kb^omNoJt2Kf<DM6y6ah~dUNjA#sootv&V-mC^!)Lk|s#MpapO?((%MxJ0_p;xvu)1K3r(@tkEfKGdQe!ugz<@&r<tF`La6Y>w=9R9rgd@<M<#uvS~+wY$bdV3q$+_&zach&8kiCgJJtIo60NN%l-ZpmM-w4!Z75gLQCCYqHR@#kntsa+UL?X(_Aon}0Gs1$Bvg%3XN?%L6+3B5rFc&g?9)#BMCUCE!gu7BxuF~g#Mr+acXjM{iCH_U6<(F}F~3Heng(^%X%C8pJ6V$zJHnk8d!8XKHXHE2QkLn_6SVvWHEjJhY0a|<_~z_M2hx3Y!5MmJOpO&mj$MPRAAbE237kX!eu^Z6Mobj2IkPm_dDCvjlnF0lthmkTi%V+aK>j&G_o-XXB3d=L#|>(oM=XqpA==z7t*kyE~}WPuRw0d7~_LT&G&ME8L~_o@pS0>x*gSWgC*rNO_y9bA5T@#RR=uRi>smB~!865Q?CS@T4ggQP#%*o*L8_cQbE0&xI^pPTqr=7Bq+EJIKofC0)b45h7OQ{o1;^+c&8>gMFM9Gy%mjk7t>$knrxJP$!4cBsP9W#eNOxzaXIi^nY-TFV1)R18UMqJ;PyBsG`c1#%t^2yMJNb5umQ>CdwyLB$NHmaBt`&iXs0?Ge_tkZS5{RZ*wQ-H8&5De4i?s$L*xWd!d{1dG*MkP|#_o!cSAowkD`TiBXAXU~-Xo7n$-imviDvX9O%!K;_w9C)2C=mf#z<U5rP!2^|~QmTZ@S|b}V1nUa@8ZIiG`D#F8(SyZ&6f`_-mVls;%@X7UqI4|X;J?6eA>)}ws<FTd_d%p8N=v|iZ(vJuOqCRjzsw&Ip-q^kYnaw;g(~SVmrLYWAXlfi#jq3y-?q~SjhfW#p~mS=`?U>ZMm{CL(k_FLkg165tsT-WQWh*srjdtV^$kSD1dC*V@^{*!6F9U(Eg0StDhYH8JkGW|+gjF}-buYi#8j5k(;~fjs3Uj2hZ9-Y-GV$gfnrs7OgA0=kZt<gv?+ea0SY<7WBkVmSHDV#txT%p6@!3@XS)rW_!oA<<cC@M6R??=RnAAdH2WySrG%{_nt@t@mgh=}sz)yFb}n#d8+!^b*6cO=)*SpW^74O`n-82vvP|eH^`>x3zYVGDx2^jM^#=7^B?FH*F^59TX+UM9{)zLn#6UN*a6rl7Fg=ID63HCq=<0hpB|V1#J7Yhwi0c{0bU|gub6vWZEHQhnZ4+mtRP!RKR=yht(0uqm3X(W&hsuuaIu1>YcY=+%O%n58bJ;z_UAB?w81Lpc$&=oLHiV@kUp9hx-f(h0B4#mHV0Txg?#c#qo*2O&VF#N{?*9P}Vytr')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_occurance_substring(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
