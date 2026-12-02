
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import empty_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Ri)lMW)6h#{uoWb4Q-Q62^r}3wG=5;=mFPOg=)@0bJZlGu>xs^(a<eqc(Ui;i4>DOPOP^c&4HSO)spC50p2(RD6?@#!>mPIWqs%EKXQ_YU4TIwO{ymZ1VlJ;*xXX%`!|5wpz2B#U))_Er9nHJCY%1gRUjw)(ZA4tD@q@87-^d-}7PiHZS!_hmbWVSLvHcjU;o%`vudh+PW`@%t8IdtWG(xr|?Iu;Y&qO*@^dZFociAF99xGeaZSuEACR42hAg(Vc0e7->oPX#;`3Grw)pV|B`XVo`P-@K2RMY00PitpQxVp@f1)d(gFRSi@%Nl{5-8I5HFl8LAQq5>Ntb*|C5W&nE(S07w`u5rny9G~(8d^Fj^WREL^@+ick(AGn}-Sl?5z$1r#9Qs}SR^&8*(}1gArM&9!s!Q5SI_v1H8}pxJA=`j#!yqyXTNi9yj<ZRhU%-)wQQ4EqaZQfvK;}?}4l;B&nnBvPXx|2MKQT#eNOBX<BuY_BirOSoNTm#wvba?=*UntKgFBRRC(4};-;UJpP`?Z4-N$5UBTJiOS){v(?xt}&5?>g;uwi_n+k$S(FuEwhW(b=dAe7=Dii0j^mRl2UO)0xc?;gE-18*#;G>xQbOfikru28!Q;BJ&)n*`fNCJ^IK7=M1lsP0+1XMIW}iWVqZ9HEfrA)1Fq-qokPbMVgj#w(6dI7U6<kn1I`m&V`Lm;4v-Uj&R_^bgQK1dQG$Pb+y^9m*rsQdCRhRMpfDQ#*$4R+K|f4!KS#zXSXZ4Bg5H+8JnPe4!P?2n-{hFvznQ&*C^dHSx&Aqv7|O&<@5(H0D_%`R?JnXYeLP+5l-oN~F>nMr+uE)N<U#ao5;Ai}M`Lb7MJe+0S4<3lO`=pCEq<5P2M#PRVo{m`vg>g1hKjZuQsGU!OuwDea@QZ}i5*S^{fHT&$WoV&=%`d@;nw5FZDC*us1Q^GP6>E!5*sk9$Zh=V_d$eb|=>CLoybltA8-cu#tqUhdDhKL_MnjXTxU+v|18^Hkx#1c>HA')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_empty_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
