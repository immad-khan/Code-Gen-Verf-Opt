
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_length as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q)xo#9e5M6T_Fo(@$%pnXm;)ZQNNCX@b5+q1uBp`%w1OZ5s;fNR{5`F+ALINTr;0u6=6o({q%nz`h^S$b-o?dnV)4}dcS9R5UulkssUA*7vbdIcC9O->6j5*iswWSZ|*YtX>R+iPS>zwl=*tf~$o!zBDy-&XajNdxGgTCY4vbnPPwP@ae#tZ{3?5Ir?z^_B6$;L)r*%*55>_T(U{04M8rMnp^dPyd9D8;u9<wWUa24%7vaqJZ0BOcjy^gG%F37qM^S33fCHC+G`{}Sp=Ch9t5s2`C_lAlQLAz>MiaJ?2wWJ#<5@Y^uzNeMJ2QE%{gt4J;sX&QV=z9Q^;bl=!TCthC%+A(tOhYGwpLVE4uDS-*qY%9mkzx^nBJW7Q(EPOkZEye}ovZLsBrz=|sR<lXCjR@4|r!d(rI~G@VK_(t5Dp3Lf<P-v#2$E#9msA^6;`XV4E+)=q40>rm;@LiZB2-9KCWj!bfXn*K;;8EZ{{S1^7bkkCQr<kxfi;DLUxl476-W*2h-|umzo##iPW1W12zRtJ`qkLGwi?6xAFNoe10UE^EOk>)QP7K$Oc36nRR%k*tXzQBWTgqQTR4*EPV{`Ih%B%Uzgp4~ztWmNgd~ndCcd2cO#hsK&Vx-f*;x#7CX^tQU6A43;Z<rCZ1v1C7`ASZs=3t|UqHOG1Pun_Ju7`hMJENb>y}5{g%O_*E}C^kp^Qf=+5BW=sXAPMW2$2%p0%cLDn%rqnvH0yJb8zCkgDn6>zEVIaAcJTKdyf=3Y5%XFfr@fR3Yq^T|-{)Td}oLONA5%XSt!~JYT7zUjR+%iHKWC#5K@tl5%;Usz#)7h3>Xs6q|iJ<Y2R<$Ct@QX7ZzbWNy6o*_X7fUbb##B*WI{Srg4|U1`nJG5th2Z6sPVax_uE7oD3U%ugenudOO_BprduWH{=@q-Zjm>;I!95u#gm6R*1P#6&#n<BvBwp>OMOWui1M**rb_T<%K-We?=%&jTtZ%Fl<dcne!8!oPi<Dsk%AEd<&*1(c|YqA#0|qA#83!R&{b6?)iC(df9-Aup3<djn~ICqxE0r4TBkxPF>V@&_dolu2y<G%|iGBPCHwg~Z;5o@P@8;)2m{{k*JDT6)VkUC|KrYuqQa?M%VYUtKk=_^i062DJ0{sd~<BzqSJiDOiAch0D-koyUxGp@hOeNpKZU`RB@EQ}?0dYf1Ro91lHgFTUyQTo&7=Kd8Jm3}xYS^Kuo2w;JLYAgZLy!_j<srj(%$8`t@_r%??@^zjk<!HlTpNCMq{r8Ub9rRVbyXYAaI`gave^@q^I=rW|mOH-5b8=+G1$GGS=$+oyn)uF$Z-NM=SQw7BIRT@mGRg+XM><y#Kka2FRvd~j}`Mv-64RVmFxvlzORf#vqpCJ^Al1gKkNOd_1vl@gOzZ}{UrsiKouPqwGJ?N9A2w6M1nU8@fyMz`eGn6sIOtl#JPG;_UA8)NRuC|uesQ>5*BR2-Buu1g!D_EU3g0Pc|NJ?WUH~4H+RFZ@I4E<e%j+96pjVO#~rN=7Zzrfsi`Xg*BGs&HJhuGXGlz$X|Q2zp3^LiW')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_length(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
