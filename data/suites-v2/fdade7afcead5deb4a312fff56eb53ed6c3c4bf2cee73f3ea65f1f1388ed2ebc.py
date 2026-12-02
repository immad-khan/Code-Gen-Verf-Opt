
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_of_digits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZNoy2A6rRl9lf*IVw7A45fzd!jatYovpoxkH14G<SNe;t^cxa-LIST$K@#OC?7q5lq7*JvCs<!LZTdEfmFK?>5U%h(E_m-N2*Of|Tsdg|G|GcclM0GT&YI0kXQ!!aj84PK~Br*)=G^uOSh{@Nf9kp(Lx7As9S0mjJ>8<MbWHO0@cs2U0SF<i_MKe_Bk;)v&WR8Bs`&Czeo6}ssv^Z@;)Swa!gCT-eVNAxg?VVl2FkJZfee=_m;4YR@OI1krm{pG*qu;2e`?{SfYQ80U^wLukZF}iTU3PZ{XlJs@-ahYcuj5UYU$yBWM82BJIwV@4){Q%Z!T8y$t!MW(_r~pqgZ-`N_jmWlwYR$uj8`2J3<vKw_SRoKegpnS3Ofc`t<|*4)y(&2i%AWI;32MtAhl`*R`V19);Y%C@+pk9Ru_-q*Ou|C=v4#rMW1VDWG6^oMcGitvcU9fd8RL7e(tZJu<6c+TyQn9ZB-A%QMxDm7BMO)9icKBcG43^hh=hpfyywi%gMN!fo}{LA;DO@y0OuJ@p$a8P5+Zq601B=%#6S4QCCPU!mvW0V3ovQ8CF@o9pd!xz>&aLN+ML&J0}~I%!C4%5Qi?y{F3tA0^|F>6-bJ=89&Zb7#8ib2_MTG>R>Otzygnnz9NsI;_VC}K5kjw<UM4Lodm5FI)Qz}T*T3)@P!QEp_N7W*O*g}boQ1SWBL`T0u+g>Ju4XvuV<#jf9x?mj1o_$Ygh*B#H1XU$63ZIOrObWo@yb++7tCcjf|I%;{8m-s4r&GQyFVQ{$s4!{1-cg1hWg`c9Q>2eI}{DMisRUVfgLC-jjF1$`^RU7HTNQjJ7DydzETC4s6WIR`<?EUf@b4O6lG)V}lQH&nylk3TlZ;bE-@?SDKSKM%oH<?a7r1ULnNcAhhoq%(ODKlUBeR6r|#0Cy&2Qrs+{iovx5x;k5J6KBB41UVdp(N?mn3vnok&bHC5VpPa|c(p2b*QK;k@ek{Btc$tLDka@bv8BHKG1Shv>JR|Am%I|BSlyCY<zM?A*>1Qz6f+Z+skg1?Wn=&N%3A4o+W|8-<h)N)<QsoEQtoufhF_7qp#xw>osz7mgd8<j?o=<ul%0am5^kf9VkWKn)l$Xj!zEr*=!^m5@T9jY>ZvhB0ux?R>$5uQ+H9g5P`f2|)WFxbh*!BdXkyl9XDSAJ(eCj6Cv5$j5rk_U{r%Ro$E2sdS4}pQy2&p`n4?Ly8kB0wJUPgf`*|#fHBBc=+2)fL{b*FDv){mI0FW}zXKmGvH=`2w')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_of_digits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
