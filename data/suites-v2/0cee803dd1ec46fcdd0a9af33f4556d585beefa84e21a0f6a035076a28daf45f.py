
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_odd_palindrome as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${^Y$5vBO6oxMe5J;#ZDu^N$nsr$QRz@-q+p_oW;7pGVMW4Wq`VbC%1t-|3b{W|{6PLZWoO6iTH_0~%H+*aFfA4>vax;7_2!fXAa9;9{>9WreQ)Hh@lOOFVP~t(peJ+$B>VbQXNYLhhwyAVff*K!DU_p@tRX!q?1&Rfz6hJ3@svz~80_siFfjKsMi3FeW9H_Hkq6Ec0qS2<Rk>YU>H|13Bcn>PGz?3vFF$v}hubL&;>Vfr7S4(g+4a{f>=25Bym0Jtts<^X6*JoL>g{r#cf&HJJEeBOcmfR4jWQ3`Q2t9$yeeKJ&mFilVY7&W06(Ho*W)GS(8&nCfM7>Ijo5eEKZLq{_0u9puRp|=qql`vNUYW_%`8bNWL!-?n@v$_h5?WUq$@Wr;=p%P4pepsz9RO}Yx~23#Vgt>ipEN3|^InKhFU1mFAtQQV8>kOZu1lWtSegc-RYhqNO-Lgq-0hU9#=rzMp49ULIDOXBXbVAHmC?*s)1a!UssWlu0d>Al%p;^RNU7e#pj19J_<|P0DCk2+1qj_A3&3{wB?;o05n3Lvp+T)7cejBh&W4;@ElTe0C3n|>xXYXBBQ7=Gk?j!@UquZr6DEdUShhpCs+?|vFLcN(C5<6iS7ry<UJI#oA#H=5)W=sc@iX<YQkWR(qXU3j;kn9Ho!&${Bi$;&^hjEKxdaz{Roz+T4v9;6p#<MWA8iu+AaId1?h1`X5_}`C_K@u}sKI0YU36BKB|oX$<7DD5if9$$O%e=>W9hmC-DJsm0xh6nc9SJ1sE>1`@tYbv>QnV*rZW45c!P}iL#h4}=z?<1E^4ruY;PjaNZ>44as)b8_rz#>BsfE<4wH!o$iyH5UOj{BPCW<UR$tB|<203fl9ta*+G-ETlBaY#uMOZ$<`CI_pEMo<&^^@oBT99NEV=AKRVL6QZ?E=;efUZppaY<fz!lI?kEy|!5HFEn<kxm06R2Ji?<a7IHfK`+Z^&=y9()3Qn1jiWt0UXM{_<}B2ff;yOa')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_odd_palindrome(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
