
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import decimal_to_binary as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#q$!-)^6s@5rGnqw5Lc$n{!QhZ8BvvG0u$jXQ5{XzDOUQy18>HH>BN7rH01F@?6Ur+8kWKgnmI)+g+~Rh3n|j?foO54Sxn5ML%EE5deRn$d-22{Zo;<cJYs`IOhks_ne^yYRp7N%r4#w{`sCP@Ir+iO6Ah@gqOG7~@@qHg8qe{|J5_~=L!%f=?Rt*%Cil=_mCs18bs>=qdLVe+{ySszW`Xc2owxB-r1CR<=U6sztqhk-<U_4R-zv-_*6!8PWG*vLozADBM+6`8uAyVpggdo0i)Vqd45MH|ROI%rt9by<W*5mBN{b6x8lDN@~UBryU&oRW0a;zumAbvj%rvb(KAcHEnrYGxwu3Iq$S;r}W0ou9d=p8X*g=Gpx<BpJFJ<Lc?B5Rv66EW-+=><=CTo^6jG3_KKwiW&kmP69WEFr^4yP`@YbXifu$Tejj8m}#0YwEMU$C{Z(-9X*c0ES#I5;9h0B&E5;u3;Dm^<Rw&qi5MPHI7;SG_*r>Cp}ZXN&{U(15^t~a8nv@89^ZCP@_PhX`X$a?7||<pEJP3HTU&3p4?q+ZKzQf7nnDs&?%yTh`2>2Gg5yX5kaW7rve@b%_5+qi*0BLgPmVII}UaS1WR@O0tKki<AV_DEJ>Q4f@&8D3hk^>c18vYlHDVw>_(t}9nMM0Zw#<y=Ew~LL;f@gnM><P_EMrB#abLgKhciqj6lO(DiWpfO9lq0zBxTw^Z5O3m@<!$*)6Dyo*!i>)5fdeMca^={#dt9paRqqTsAh?TD0>-a!XT+qw{&hn_aY}e>CUCSoNKO;6q>rW^*rNVxsP<RF@Fiip)lZO;9n?_y8<n6u%FzB<0=UT2X|n(^^sWYohv0>W@JSqnRr(U$j%m!j1693bx^ODenRGdaNG)G_7EwsEH!B)y+<QxI2EUHtzg+{r39cO47!I%%U`X9CU-vetLS0UU&!uoO^~oScyY_d~XG7qDn+AW0Rt-|3iWcY7LG{W>9+q4yPJ8sO=8s!+}dDbC(iv59cfuI4U6Aih#gkAIT3HmmbIm0+;?v6cYTJ$g`tg&ALWx)8<0QOdZSlOlIMUq0uXGXh?Ec6%7s9?DHo0F}G&rAVJ}CA=JQ)pOzI&(pMn=>k(PC&9XvP?8~Ju<#;r=xyb6V{H5Brjq0(3?S+8>S1%;;axd(bM{7ELboda9F@2MlJ}-SLx>D=-IiuQA!S?3YR<g)8tbzpEE|cOChPP%g$lM&W+=$G3vS5r(Z?JTK{$_wyUovlfZ9lD5GBTN+|44SqAnO$ciJ+gz?KT4acz$D|)z_jvWanhQOB@rItn|No_*OPW5{axDS$EzCvT!LM`apyi;|K>A7XaXuWUss>^ePG;gFKa8rT!~e`bJh;4!2H;y9he|n>&mdvNFC>ifEhS@`^gUtmMwl`_;PSe(Gyq%DRT*5$&!`?P^<sQ{t9DSM-U5nKGRHB$3B3x6FVf=eyN#o~pbjDZe0bGa_*n0b=D&r!&Q)ZGQF)N~qeWNCzd8P;K6w>d_WjQnktWwOWj_C*oNTO@_IhrQA?*GR;8fe2t|<Ctrbp5IhH781;SF6{Pbe8j}Fl%LEX;wk`Tb5<{IMk+!kSSHfYg*?GblCEvo1sh^M=CBjLV`RUN->YgBWp~_BBA;ASo0VNxe_2}ih@K-xl=^J|o5w)S~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_decimal_to_binary(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
