
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_all_spaces as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*OK%)S5H_-7d)G0Ma6)2R3GHZ|b$AG20*V3>1_xtuie!a65J-D~wGr!GT1IG_w~#;_P!I$J65_;-BSPHy1qir6F8q!;F|Y2a>gn#One8RR9Gpx)s;jHMdd}W{XJTUF?Bwmc!hgh(!SG<Wzt7l!_q)8)6Z6SH`no08F}Y4I?CtG$!#DPNXTSSqr~8UnL>r@NIi-l4Rz&ho!TGDvlFGZMqBVa{sP|d9k57lMYPgvZ#1kishvt@Dvn_+nTjb~1${0nsJBG8Yf^wb)&b7#M)59S)+Rtl<B(hrKgl|kNkD?x5bi}$<&Bglv+`xo^zfwXSiI7-AOq+G_z6W+k*-v8fmM=(pgEo=#;O=C&nU3=X;I0C@Q{l(Jy4c5INB0D4ux56h<VD`8U`n(a&1AMA*)k01H)zNkEW#V4lk;+N*)VxnPM$PO&dJI9;PpOWcNUa1RJIG1kP7^mLB5%UMME8nm3$SW6(eaBx4aDRqmfmoe^p1DqbX+5x*Z8PXhZZ`Z7~FA8>;0+rS_tI6>Rfj3>5-litUQ)1ht?*8HGw(q+H6emyd|wnvUhQ2=tGpd{m0`r;EA6K$}iz@`vEynnGU@{2qqeW>t)M1fufEJhXar*sW$L>Je~ts>J2Rm9e-nniIR1;pindYe7w|p926DGwFYo=;K;#2!hsmsF)RLxFG|UsD1&;<#>D+4ukQz3x;8}>$e)Y<q;4E6#10hqnATvD>}o<tWB$8gLXG#Xisk7j_<*Ygv$nm%RJ7Uo`G|cM}85G9@=~M`fGc93yw9zb&|w3MAwHv#U|~0OQEb1#}<ke%N3uObU*H9$@SRE&Fv9@ij*YQNq|Iq6c@ic49)>t(^DJMeHv?+k6^r?v1)il!Zr!146*EHZFCiMh#6$UL5-TK6b29rvlm=l3pd5g4y};rV@wdt<eaYhzS2FxP&Pg2(B=yM@IbpJ`_-dimC%&XYN%90Ns6)qgUE9b6h%des{(#ZBBF?hxkCQ4K4N$6XXDkIXECt<DSX9BL7o@VoQe`Cwc(BNac{en+5ZG5ZI%~~hsJjU8sD0%MVx!0l(t1#r|7;rhI))z%7)BtI_fqmnJgua(%&9`8OrT}XkDBZTiK0C#vje@QH#}BmW2-wdb<Z9`3@w1qfiVi7A+f7Q)N0?tJT=hBK(==5iO-t=lwX|D%4oCSAE1<k%Q6O0Kw5{9M6TtSQi#vXK3+^??E-S9JzHCERW{$WEcw{EQU7`-?Nfq-h)hTR}T8jYt#=;SsYq7^_Bz3^_Mm3i^zx6tiGR9+7?M-J<rp|04DK^51t3aezr#mi49#o1P;tn{DFDNiER7zr$l!M-q+-b+~0;)<xvBt%ZNKr1DnqXW~C(gThND1hD-Snjx4DNoasS&vbUkR-DEh2Ox7N@$a(x3r4lXT!&wDQMh&+2;H6%oeAyZBs^50DioWe+q)A_QS`<UHRl->oXky3`f&E$j<LQB>!|~Z><)yKU_xMLpgMWErQSaGQq2Z;;CMD*rO@2kY8bIMF8a;vXdO%a@Y{BGJKEWSkIVlG4Pr<IvPWZQudM|N`=Z>Hs#0}kuv#O|&X*yP~X0kG+<VMj_^d?raaG?{`J>@@j#8yOV*x&b~=&fQ!r)SZ$_JXU!z{dN@H#ii(^P4a%TsDzI7c2Ywfn~#Py;Kio(k1*0^kaa8V}1*L4Mg<#*O2=;a4;_WkLTlbd<XffVmaPbJAQIp3U@Dv3(I#o%C|+%WqP+aNURN$kLytxl723zeKJi-UfG)e4gzLsH^RyH5Dh=q<D&6HN_`T!th>FB$?d2s|7vDmGfi+M({kP)3_X=6);iwqTg3Ssze)xPUq~c8?`Jyg@UKH>RlhEerKfm@vuSZzvoKYMU@2F~tIx)@R5WerTV)OVRnkI5`PKi%u=VeP$V2@LjpQV;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_all_spaces(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
