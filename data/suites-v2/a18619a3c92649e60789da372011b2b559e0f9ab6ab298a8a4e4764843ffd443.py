
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_to_dict as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R*^d-O81L!X8E1zTOvGiEu(|>7BS9r{D6kKT4<x$ris!>DGp?G=?xYmS(m<lbgT#neqM#8Ee8BLa;t@AKc*isPpizf-KWsYw1EzUlepOvxcXd~FR}ai2znSj-?(eJbtLmfIIF55c`Dh70RUbco1#k+W4mh<7tlR~Ux$-aT1AvfK<-L`gNDe3TIpB%kCu#g@B&P=G2h>UIf`l9}`XKcCr9vMx{s5Q5<#PKLl0Az6r^V$Qa=b`pO$b>GI1_L_;4;8ffK7mLE}e@5Av*&w2v`Cb0t^F|D)!d66P;3nvvx`o{v!Ung-hv_nx61-85uhQfEny8QZ}l_AgDCj?WtB!X02vWooGyVzd?1jH8nM}EvQVgM!OYM+gn+e#$(GNU<Kf8z&U_(0p}$Qb;*tz+0jpS)TJGsEn!Udyu&~LZ{%$A`}g5f8RM+sRsR@g53f!i3w2#cx-KGJ7n80_G`eEu4chvVNf`HoY%S`?N|Jji>AGBJy{^KBsEDb;^rfgFG?mQ&%0|>kta!qz35&>MS3t~az#70>z&gN{nF;>>JA4+~1ZF)YVFLwbBL!>BHbi_8x)veQ5bBGkZd*KbGa`&6)-6^`;I_610d>c6eO*mD>qd1{)H3gGvuVE&(Dc}~2KVC%qaeGv#mMQr;w<_MxfU6+Sk&5htI09vC6c;1osGOwElVf!N|gwcW(RJgVO6QuDK~YMnu-Hxd?&kJqJcf08Dql$2;7N@?DlX2sk#wx6X0f2b<0Ung@xg<TS?PxfZG9gkfu8UcR86$+Y|?J=@toH#FE@X2^w>vO^?k>C~OZIG8+~$69vo{@t{<Z(UeVuIfW^fgiT>;2z#4})$UB>L$L)pcLOE?_W<q%+?TK$3Ol7%cB;Kt)-{AZ4Ot;=giD{Mn9RtVtW9PRVY05J+eOC+qkM8r_X8fttsmPl8E#DM2jzo+ZSqnV%ubPZGz&@F0UlrnU?*wZrE|=3doM`Dd@Rgjxz*OV6#DfLiF=qda%H<o*=Uv?P2`?jHTU0<*+HR(lzQwDQuQd{F;ew7soLY1`rZ;_-I*SzCT3VcHfNkCGD}O9K2UsDBOdg)C5o5}&OSB&c;vCYl#{0bPXnF-JWDxw&dKcen!QTOvrIzU<85`at)6e6hlCdZ`vCg^F9KdtEiTgONf+<<^4eoBL+$~<D}Yx4uK`{M90a`K^tSvfQSBvIMhz_SY>ZP>je83r+mbNvMA4lA#f}q)0B@2u;~Mox$nV4+A-Rt@Y)7a+s#vVAVO{m+v!vEY#FwKbpD^Z&)k>!poZ9XZjmO@iY`qP52XF-NE+y(c!25s?bRL?HEk2Hq{`JN<My=pOz?`G0X}evjO3FUUuQRhj<BCBUmaBvrvMZ{y^{9p|35|Kzj9vNMFn?o%_+tv%CxA~WUY`LzmqBA+0KRn8VJEhTO)*RJnghQ|Hi)lCebgns27IGt?^{C(`;tc;AzO3Per(Ojr+H(G2vd#nFu7IZArj+C7_(ivl6<M4GO-`XeBxj~%73XXN7T|ST2xuqnRg=0sir!tM$7bGJYM!iSdwjlzxJ@}3O|v9KdY6|^J|J_l9B)O*e{g4Uje@XI&_Z+<31Q?7q$AlA*T|?8-z5v#|=6W9b>;k{2%1WpMbw8et(m9{{a5wW*i5Pil7n')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_to_dict(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
