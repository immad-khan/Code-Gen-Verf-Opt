
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import index_minimum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oDONbmrbi1p2X5EcZ&>#T=3PEBJ!5jo{nMs(CB^y|G{0zy#&d%WUG9RqONHFRlo|1zG5(#(^Jmnw+^kRqyJt%^(M?rGXOOOV=<d(T;SNBYBRlQeTUEMvilU!!Hs`|Zp|4&ul?Jq1Wyh!d^;om93p6!wIx_7o4d=?L?tKML<(>WLX8jmY)dh~493)<n3R>Gf#4BcYTx5sZE^*$I5+rdZi&|UWi7rfvWgIz{o$-3tUEh`3H_j-MA5L_K&s$J-?ecxfQPxG+Wc;A&_cR;Ib`56SYTkH87ooJnHR3Dz1JXeo&J=*i*HM*CFb(FBK2pha)$wce}h@6pAYkU3Ri*PU^CtF9F;nZTiGuZU{ehf9TPt+RWY(f*;hmHIV@7*DL-#zM`_uF(An|D|J5VApEKxmG(qWj~4xQWa&<8T`*eHp`+@D&ZbL1%)RtoZ$jG@KQ`*Q2``l0!Tam*YNy8*}es+#9ox3z5FYQ(#9{&a0;?Ge+xKNX8ZBswhsLjCFbpb1l6V=o$}KnXcd~2%2UiCJ^W9tpe1g3OSlLu@A*Av|Z4b2={jU^PW*ek#w9`=leXC>KsZ=CD4n&txN?fp-qNT+`5uY&WZ?_tkJ6lB#n7QBh4cqdm)6G#ohou<;wJqmQJ=NpgZXOHvy&QnMDTKj(p!ChL+^#PJVm%0VEPMFDQgZe?rL0L54umFTm8xO;wokwzBb&9>&C&_B&z^JW8^SGJ4{jr725nQi6eS!fp7cW<zrxMEv)(GD?Jh2U`{JigoEfAS#tgy2!_Ut(?ZAJ2^E!0vjL(yc5BcSm{Xwn551C>26EcjDTW%dzJ1%pz-)8*57+AIcTYsvCo3qPPfyvh~<Q9XE0Wtw`2<@ycr3E#j>2NH_c2ud5azdoXtFyE9~qL5XPJ)Z50ED5yQ-uPgj9yqRC61qH8?d;=?C0l_Xn8$T2Soy4g%Unri6F1htUzHWPGcr6<P>p>_QFxDJ#8?S~rtSx;_+2y&??(L@|8lEmfWX@?8w*O1_^>r%hO5>0BG#`j)dA!1sr^+E$HEGa&Pe63}ScZqM1yjFI3DdV8uYSVqH5#I(h?|hI`#H}9@Whlx7`kTg$98QeRFnr7v0k*Qlz*(K(DUK!o09kCVPZw0m|J&5J9ND*;Ih^YOFr&;0o<c&iZJh%M{Lx)D4Dy+dKVtBxu748XC@BLyYtN5poAfywnpgSx1RB^ue&5G*HAJy4TORO<?p2_Tv<BR)IyekWD6^(3+9;{>nH9tbM8=lu!-=9{nJXlfbzAPC9MDjXCra)sPlKJ)J7&UBZP+#gSh@j32ug%zJi&r@_|Kw>&`Ir&WreL_jn^i^ZPCISc~K0O=aAs4u3>}gOfsMFFiW#l3$m3=uB69LZCEL0>`FcdVd`NlA`~Iw`jnU>{BDZPr&loDL^7ITBgv+@RF*BTe-Et8<n{s!2R{QZdj#~OQrng`Uu8P){tMB5wA?IQV9<M5S!r~^8VfpLH??s)|1ThSeu4?Tk7NeL#}NM^nQI1RB-n-81b(n2-tRoYzp*?uuY#q5s(qccr#(f?YN~v<5W*5YK=P*=ceE5vpQz1)PpD-23V|hty5r=okLo0IjahzANRI=u(?8vU%XE!kK|<g>VfGDFN~mCj75X+0h@X1q`{dv>Ky1*Ahkv5^=DhH46PUA%?<JJY+knTuI1_gleg8b7^_0^aSXq6HXunuR2e!BbwkYScC*`9mdJQC^^nkVl@zUjwz<E?t3#2!Ap*&ueP~x{AL3ydfc#Dbgf6Ju`H2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_index_minimum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
