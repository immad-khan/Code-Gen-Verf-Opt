
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_Occ as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$_OKux64E20%kCNC<8l>HI+lv%g`U-3vz$gY7U^WuwsLoBgs=g%k8KWCVBqfS`B;P2Xe>R)VkLI)1f0pk0F^<!%8kgq!G5tg}{Q7-?TLnv_7pQK|@8?@}UaI$?n%nSm+t4-uu)3uJR0@03cR9`D<yNUk#!bBy{oyXM%>sXR`lsmEohy2F&g}Wb@lq>Q@H;58OJ}0Pv8VPZ)7_A68X(`bms)0dZKV@&!-L9lh*Siu@}Vx3$}kg5NYgIhsbP{CaI$bG=sR1FQ~9u1J=|HPzuvCNuNIxbtOyJE&#+Vo%dAk{n!QeMm&}0o*(Jf}F7)t09ONLaOtCNpg(3s`W)&wWvIK>i)1I00p4kGdLg!{qr1PZ|^_htKE)LZdQ&IwlE449Q`WUpA2$B|Xx@#cM&o(XBea@5b)MKh=$O9mBUZ6f;{jWlY6-J_TuMO@<2CJtYIk5_G|A$1K7ejCf%}<0LVe=5cGb#d4VcXgz8Xoz)!#xgo33)-9@hOFZ+;_@GCa{2Ld9!W9!R9UWni!LIiuljQutx<|GIuLV&bH>Baq^COCo$wOfriIld%$Dz?j3aAl@l1<hC<^A3Z^06*373^i*7;1J^GEqRw&@tHG3APpl>nSj?q+3A)6;QmJ{1v2YC2Y*1>npcKT-U<jHmqo-i<ho%Avr1=IV0qu`|Y%byo%tM264YDf#D^rg_}ep_MYi4S}ZoDCfx$V87vb`T|n;tChFnJR+2P2tAA7F;6GwL&96JD7s#f%lN&LzMJ(w~F(OkEo?$pIa(<I2Nf`)66nZdZU-crV)vv_#G8%-%&%XS_?$8Mk+m{RzGhhce|=6@)t9<uA&K9oiYO}xh4GQNyb&H<S(#Xs3W>$$a=aA14b3u>zIJGBgr%|Bj(8)?T8!}k?nz~Ek-M$FDu=lFS5tayOF(7D2+Eiqvm^;Pw*?V7KXSU$3R=;aez=QKV*JTCqkg-Bibj!Stb;F&2wfUlyVw&s9s|&n<)O67nv%1c$OZ=Cn%FYd#S~@_L2?07ucu4LGoAs*YFR790&p')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_Occ(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
