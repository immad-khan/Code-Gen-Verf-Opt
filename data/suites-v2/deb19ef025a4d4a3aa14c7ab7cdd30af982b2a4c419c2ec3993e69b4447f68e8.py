
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_Consecutive as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SA$#KIl43sJAvhr6AX~YF&{K=$&yw$ENP!}<kF<?Lokkp6Cm`iAh#l^>O(=?y$<MRCT(><3h{kMg*v}uWHNgMauJ8VseH6hl7So;J^%Z*^Igaxs=+aN>R^s=#I85RjP8;G6|J$=u@4q2=^z${%3W0_rKJWrZ0i0sa%i1b+^!6VXUJ;I*e<!!Rek<jsoSO@`Z$e23mBr6mOVkeXx7>zGPf_1{K&%8f!Q1bSGLohV9VjZcq$arw|1hfWu1?J}79vx`CQ|k8YWN`c87+wF%B4W>Xts8b@t#}+oTx;FT>*Rr%PPxe}VTd`y3Vnm534~=MZfTn6e3VA=2@8spnQQa$ILftAe$SF?1XP&~&>>2MB`u3DU0|lKyr3CWOwfveR$8m+e!bz}37oS0yKhu=Ir<HqV(}Mn6l6H)OJ;{s$?Xm+(Nnvi;aF57E%~aLA3#_sw*+wwK|Xf_%?v26nZQ-%6ytj7Dk-t?!YiS|DJx=qpvu8v@{Fr;yZ@)i71n1(4tWk#Rd(OGh){_QLf-H2^1z4OEbTD_uF1Ad79mv<r8U(tYt&Os>C4dJ@`Bx^G^+f#Lz0R+mR1(B?OGPMgZN#4m0V)JY*gHIhCXcEeGHhz?c8JuBrvl(c*3D3{#~SlIrAX5a^+Nmwf9b|dIk~ms-_6az0cQrRIyy_X%IJ6V}>=$DPBQrpl_iGFke;+B9QMY{i2#Z$j%NRfP+y^N(ZYF$ge=K*%@T~hiraiG`nM~sQv*dTo36')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_Consecutive(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
