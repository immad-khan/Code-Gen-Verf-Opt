
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import zero_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SJ8#rL5H|PX?s9p6kOCqFiqcT?1I`VR_yJUimQ#upInnbU=%A;8jv{I3BTA5vkgf@Eff$-dpb*}8ckO-7?9Q%ZMH4^P<9W}wbF*odW!KxYbLGD~izO*CM%ZQ1V&q?W6u%hhm6ua~?+?5D%SfADcG!dS?5tms$>!?a`>$^9k2iI;Q@*Gz&$^8C>KCUAjIg(-14f4O9)CJwY_sZ+YzLAVTe<bKlxOQZ6N+DcV`oeCSBeWDi-lUHcv3Mteqb_dClN%lZW8gS*^WJ%+~CJo<;|h|*r0Y=@w+rOx3loV4@ORFe{7wUB*OLtb3NR+RsOvn6CLSi_UtJ;K3f`E2I<H%^;CYe(9C|U_*_X3h~|Vl?>0Z4Q0?S3V5Q$i-jrDvXJ&@gbd`}_O(J4z6d@1i2<v(&H)G-q@_MnMWc*$gvco(^VTzzy@D38=<C^8to+&^JxU|mTq_pCL7#e)B>xE(F)28d!aD`y@xcE32V;tk_^*w%^M5nwKY%0z~{pdD!X&-bc>IJ{egiwcQr~=^>Yj(dp9rtXqw>{h4o_$mt`w@CoP4<H&Pg?s&Fu*`QkIUy#Zq_d7i!opYDTxhqMcDdtJW%;p@(4bj2DgqjIBEe4DQCKrzm2<8q+ly2wxe*|>o%KP83~mMEH~YZRAmb*#}V*wi1AUR=YGI7m*UebHXECrmwHxlcDKKbz16vEUZM>bhSXkWJZK@gU1o$5JqQHE(6>ASfmwP*0RX2T4!q0&K5kWoQkk6vQd#gh9Y@3zuPT8)CfLrQJft>zxes<bej;A7#j~TrFOT&B%?rm=+~w!ZIXbv&(F_f~oFJ`viTER2bA+!$b!f>OGYNrnqy$|Kvh{NmA8pn5T-fKwNG<PEZVoZ1+8c+>5w0_KZJw^}@2u^=gQTUl|Ij8T3bR@SP6EOdB~XtphWAE7C4UgWkQ&{RqQ(F5BX$%JF!ATL-O64=6^FV-hH<5Wy$YJgWHXY|%Iv0iWU~u?2Ub=jLi0}Mmlln<uFtPN#B$a2rgv^97V}(yH>XrJrN|SW_B$^K){CC-y4K@+Od|TI-tH5|cc|^<0|ely$zAf$E)8%B4V{89j1@`@Djdn8W?`DE>{*!U7PY?%Ks{#!k3v0apV9(iPH2DOj%{h+wwA<AeyDy(OW2`7MU}865}}3izi2!!&khY~)lA!o976TV#22xn(FH&<6bM=sS+IHwp=!lP{cMMpWxklzW&{IZJ9#^gG@-IQSgM4%NTn)%CZvh74vk;Znl%!>0JKoWCLLN_M*I$eOUgPb;Y!lMIyIwg10Kb11iWm8&z+5c@;QJcDUOGI&Y7w1*)gO5IdVQu9Z|643_w)WoJ+y-(41>zzJtL9RDT5HqB6Ds$xw$o!DOK{xm+O*O)}w+H{svC{B@l#aWi;XGD~d5X6vh9;B%|ZH642R92MT8LQ{P`*0t%K@(d(}6*G=!(3Tz@Gn{;qsrVlySbiG')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_zero_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
