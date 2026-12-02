
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import second_smallest as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o^y^_-~5DxK$z+8NZd4>B4$Aes%20EJS7>3SoL&uxIBhX(%!!UjWDnjHL%gE8LwbHJBpjZ^2Z28-7rTvlo^l7nJ+*eP}PXE1seiEH(b<30Z`1^P~c7K#O{aUmagLoMFuho_1Abu_Se?PvqD|M+d?rGQm-ni5qlsM??m2rLY$E|v?Y8b7%&@DAw_j0(QQz+V6iOZqYy-=+y)mjg&zO#P#!Wint09J<38q+9tS_gfHjc(P34%$YE?YY+4o$lAzwRW2vHAy>`7Fk&~J#C6p*2+tFWzCOS%5S0m<q>k797-Snk;!rCcUu}R7&*(43vOYX-TJ2^l%zAB3gwRc+}(eMM^5-nm|m3S6D{IkE?gjajhj9a@Bo=qfesxtsbajkiGpVhzLEv%wr2G&(MJ`e{2(wjNUtJLJLf7YB6vXIX()|mafwoH%by!}@^1jEqffaYk!{epG6s~hW538`!}4OHcFf~OLKxt1BPBZb2EoIVvU}bp@7HZ2X+koaCMH;dSLjd5;AE#os$&8gD}r|$N&aO(Pa~n*0>$W{BKCxL*NXqfBwwIrN;h;qjrqBGZW9Kx=}2}gCwN^;5pEuXk}7Pm#ibl!OHO4w2QJ2z30~vb^YKHP)1pQ<I_-^qq-UK1Q<ejUr0eGB39)pKXWfh+h+Ck%GEvimzX~%0w0<ua7%^%QTiCXy?j~w;m^fJ2bd9}2Rw^>tv#?#NM~3hOgNnQCyCvgA#N}pMUg}0?1wht#YJC}W##BE%u2rNZ-mM-je3r!Fc><+q;q4<SC}4C-pQ-sor=He3G2Gf1rs&nf@&{-(W-Nf+hfFpEISkh|{c$xb;YsYa+Z7x+q%7u9_yLjCl%aV9VMF~sl%Eh2;^B;KvsGBE{0&heu?U`69CPY*a#mRIpq5uoN{iun6X9j?(+;+!g_pD5S#2#{@db5$1P`YCh|B1_sKE9{h=?191JNqa^34+x1&~DHXB>e$Nfs#9-&s23eo~`3e*@WcRixPAmaZn<R3||JO#(YRC#PPz4bH=JWF=|%<HgDz?V24S=$lFuN}^3Hz>DrJfQ46SzN2)L2W0d$Mu5@r1vqibJy29Ik4Kmvsq-}<A05>C+UzC|{d4!m946A|?l~p}<$wb4;HjtU#F2|K!PgLFWfZZ#IO&C7rHyfSVSF*Z-31dF{aBLgiKP0>Do975$K@>g5$NE1IjT2GeE9PA=jX@o@4g)*YS__soh|8UfhVIUU9bZIaZy0gafp>a`~@xHBy0')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_second_smallest(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
