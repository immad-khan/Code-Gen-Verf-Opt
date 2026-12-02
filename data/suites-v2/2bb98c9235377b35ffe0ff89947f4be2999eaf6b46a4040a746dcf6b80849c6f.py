
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_sub_array_sum_repeated as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RNoy2A6z(LG%`7t-&B(Y#K_mthFCs({1P9cEBBEk~iU)B(B(xXNn<#=PD1rwMg5bfMzd-OH{sTeCLGWaG@)*}~-q%cZSJkVf%ehq2)AiNczPEHOw~{289atXd{8^}U7O{$!wVkE)rQL3eHZ6ETTg2wh((LZ1C8c+1KP`A1qFwYT=Gm>{FCF-&vtVnsREk@1!XW)TE{~?i){ibo092*_jueqly^r3FN>zT7xL<^<(c>^3v_ij)%ESA+2(e4o145vO7&G<2k(nOH?8xl=DuaYZ=VFjkgj`cZ4*QY#ZCVO`91TZ!zemI2u$$5FI>A3Vyw<QqihdIZeEzl~_j`~9P*si8WVo?|Or)O02nPFiMhm7zyh*g|f;oA1rBo-<by6mQkX?nu%Cl>ap-jCDV;;r?4*ok8ZAM)+1HoJ$&0P5Obu=6#yrkQbZH==fo%bm-Xj29uxzQ_SC}qX-UY&;e^vIw~O`29u97&Vzjdlvy_8>+ukf(hN=UM^E;hktwh0&lY-Oo|_ZH&bz2^$S0KokBT4HzodRF$1UO1J7<E0lyr8LpuuY;pvStFU><&pY%e&-sthr)l*Xn^)_nvH3XV*9{KcVfaX$@$5~^L<Y1!EXR3dKC;?+eL8E<D>R|V*w#p2j{<?3zhEd6+Bk9eL7x|fY+jf%1anEYViSDS6FAoWXa!GwNUjp1qRa##SC|@ltB4#c6SJJ|k^xy=*it-lB+!4zWVu;<NLVU0Y`R&ggjAXAi|uV-;$lo(@IooL0fNV+U_4&vl@~C#+}BU@Od2&N)Oq!<`%KfEQkSM--(inW+46?Id%2`fwYL2-(Fh;m1(~v0JkIc8D&Nk)wzGzPp>+@Ty)PMMt1?SQm^fveqjG9~?}pARfN$qX;;!N7o=Oe>pGgN?+!o!~w9`;>-$nZr{J6$D#hp1Q08I~)?Mxum#Smn+s69=c39PejMb&nw3%BLDHe)iwh`8r~bH*-7IF_qE<~lzP(z`ymGsfv52YpLTQfRB6jp(@vm&g6KFYftmrZ$8solm>h)P|92S0i!4Cyr~h*s{Su;$20h8TU!$y4Y~iOyGj_Npz&R%YbhV2UtI;piIl>I>h*=IXkA;qp6C;oU_#g&tkwNxM+BgY-xb)uN=l&??EARw=Y~1ws3KY_0@3QbfD{SxN<cZN_X(&g&{a}Mu4SrF@iy}D~90EFGPx2YsMJFYtrcfRrREyx0>Yzq{g*<dfeSp5#Cy-B0-#K{sYmOw9W')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_sub_array_sum_repeated(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
