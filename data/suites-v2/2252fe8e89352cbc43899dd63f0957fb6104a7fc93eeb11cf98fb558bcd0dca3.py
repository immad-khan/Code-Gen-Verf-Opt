
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import frequency as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q(U2GIp6rSCk-BwynBhVPAp;j;wL0kH>Q5rf)!>vvFy9`^EkYKf)ZW~kBQmBIw9(?eHp9i0$iSZ{5@<J&|Lyaa&^ufeH!b2672jGE(4Ma@@`%q(@dxtr*v**n2>~5RXhu-eJGw0rO&-u=G&Y4>=Ns_h(ZuyOW`vS(0^6`OBQ(`Lf!T6Jy^;U^7#QCpy00!AP1RYb54DpqaQ(SgV;TH%=upC0mLA1=ZXT&-`Myo#GvUunDwTkxnwm*LTWlKcSzL_i?ZmQ{1w11-W)1Pf>P>7R)9z|h=*u(4b%qdoC47$IyLk}Ej>(E2d;SaU$Uftgw)k~wpJ!3;h2PX7jdu!*&o}?77pbh2u<{>2dlrgA`sZ3Q>X8H#`r`3DLP|uv2N@l8SD(j-L1ZZ$9`yCg_;;=yW8><Dn*TqL=%U}c{Z-@|=S!4Tvkxmf)?YsYI<Bu0MWc4o&it>V0*DKRsupSOf;47u@v3y`ukO~ja%*@Ta^z}Lge3BE>i|lYi<8JECD&AkE4(34C{(O7axAnoWBBCx{#h=G!mzI`d*Z8nt3}R7;$G+gx3Ja~KUy#*YjFj{pvdPW`wSYQng%wLmIJ|{9RKgr<JmbO*$iilrnN0&?440+bpUbbf58^czzj`_ay9=(vu<cgpDj9Rn8xzj(gENRLc+D6Tk>a;MJ^0D*@u4sQNy2ieW=nHZ{dulA|CQ?H(`(k{QtyG)pw@7>M*Had@8&88D=FG59Bq0aYLN7b`ROY1(=tTjEZS7EELJ3?5c<+Nnqekzd$xk%lZ^@T=i@@F2;gJ7z_Ei;%`YfjsvBo@0GSe(QFJLyWe0QJj|`SSeijgZ^5&2{tz^l&K^GMtCbV$)R3WpJJC6Q;&`Swz?h6Mxd#--`dYavL{`E%N;Ldk)llZF7<e2xIT}~}}9-xinxdB1tDMcM6FK-@wb-Yn2uv4>(E4qV-zh+q>Gp|OZ^t@`Crw(40k)l|?%N@hxBa2aQQI;z}`}beJ^xWeHCAH+08%~EOyJnlWdaEyr%%$@r84x@sIHDW5A{V_OQ>t!mj-b6|dT+EP!&qfxQ}py|Cp59U3&sS7V|V#8?uOV;bnJ(6z!71}&fjzw*=2|O-&d~Oye&l%+JOg;Zk{_8Oz1%^{=uR5kJV=0_?RBpUcUp7ob)xC6f*ciXnp@&kD^JZ`=|Cal_o&dq;H362sPFTzA}D=!y?3MP5#2!Y4tl(j?&)DMZcH~^Dab)kN_frMj~5B0hL=yEE6AyOwMWB-Pt=nmT9A;Z#0c-o_t`D+ul?so*+h-JGeOCgK({948srW9jfnhzjrnR2pvwy$KO43@>x$gEL$Bc><^GvzkKo3-m~oq?X6b^s?UzJCkPXG{>JI@`3#GWNB;exS;;5Oqf@EQ2ACf92QetRpw<Ecft80}O-+VwbShfky<NYx40b1=V0Ed}?RLUht8+}6HG%!T-dPw3B1tO@>LmAuo9_CkG6$mzK;t#e7$eef5j>8Q0%y0_CAvZQ`P{|nO;SbHufcY)WwM<Io7O>&TJ~;OEvg&-56QF3KL')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_frequency(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
