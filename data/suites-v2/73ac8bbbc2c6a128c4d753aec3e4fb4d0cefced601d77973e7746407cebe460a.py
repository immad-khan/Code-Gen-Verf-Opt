
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import pair_xor_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#ry^hmB5Z*Yk59fSIxa5-DiQ*b0IDsf5ArKXajshx9AaoR9BpOTfNbm%_03`?tuI334#X-##(E2UNOtiaRd+qF>v(3cuu4iVyot;1X{1qYOYWF-?{v7v~BoBeaK(>HHKycv3lH8+HyGxScZM=ee89tO0X9aZDY7GBI#R+}5-GSQ)orM!t3_~X50$hQl9G=KVOOih96c|n5_FyfeY)Ba)k9-@hP>CHNz#xYyIgVZgvI}Gk1Z5n6=$HM1=xvGUq){Dyh0K2z5s^Kq$}OfWvr9#mdq&u-7$MxS`V3c(tfoL_K;}U9DJ(1YZUMr5_}BnYWQ4g0&{PMYnLCt@`}P|zLX{m7>qB9%B;c1H`LnsIKiE-3GZ7V&oTdD`7f8_!-ytqN1A0=yK={dwjFyysu=l|R*uX$~+S`b^1)}IZIxqbj_%Qd0-TJ33;a_s`T7C-;*%|R+Nbom(w^d3=3`ECtRQt5fB-jLWUQUR?CMR{UOcY_^5o+NyLPb<3v&d_GZuaRE(Re+Cf0&Y9X*fZuNQ83h+pIst)!gqE<j10X)e|%+u3@(MZ5hzNVru5WK#=ogVxYv7F>>SQ--HDv=88%LPUI(yAJ6ixbxciU?$|^gdo~fQ%;&^g(hX0fqd<8(TK1;9JuCl%XdV#1TZ+;a#6A@=%xTX9y;Mjo7-@MfCr(Qe<P%XoHw&#=@HbhL4=L=;J{v`HRAIRgmC<h~{UG*<#faX^Kg-vwP%%a|8=5}tw37pl*P92=ZGXjnZ4?I5d1P-;Y^zq}QN!*lm{H9B;_g2q-dy4y+p3yInV|_{Yvnev_p<s+LZ)|(A+^rb2Xt~9?TZ7661AuAtnV#xK^OGJ*af)>_1KIPj_PKU*#RTfWLDNZt!*@DM7L&`6|mNa8PEDH;>*@@OigcYtN5D8v3%Uu7sj4*$flHn_en>}a-<C@OBeGgky@W2%aAb;QfUt%9wX>Kq8H-XtJQ)Mtp1fm5QUn2EV6Xt!G?_ek)}HBwFs&&CB};Clr+(=oj!HzYp0>2RMhTu5zV2<h?gT>b|rfkTH94#P-2mQgiK%61Y{)Q#RN4f(OzF`Ku6QJp|>ogTA~_ep@s>dV6PiXfUDhs9Z{-&Vb1E_>;Wk+X{Nm-!_LXqBAPt6;tPq^D^UuzY+dQ0JmMObKREEb2-Qg3eQPI!k5xTQ!ces-+)ju=&g{6gwEq2#R-ug_HodPvReC&@+-rP$D5B3pQZxD`;H&Rt@W7@ntS~<%^)Vo-<F@fY)N&<=f#6$jP5o8ceZDsuCScfK;;r7M*WCJFkOcH9y)Jifr3j$V{$xp@_<>jLM?YFIhP8pkKx3FT@UUgsL6S9i6?_HvJbxN&M85-F{S3{+OaAIdh}O1W1%Ax*kg;@^T;xx{Is69;V7P|')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_pair_xor_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
