
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Rotations as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9OKTNL6wY{Op)<44L}f5;2A@F?R0NZyi>L!5D2k84MOS1p9k@(r1ZBX8*$A_6;m(DqzaXplSjDwJz>PmZ&mYj0GToh<o3FahsXA5NH#dSENN(48d|y?cbLw>8&ilVdMn)z&?|;bu{QF~)A5?stUK`qy7}|mZoy5#g2S;`!mBY{ul#f>Bxxy$a?5`<+YTsl(n(Ss2^B>xcN@I*W8bgg!4rB+H+|4O;bIGkQ56B2P#3h87Z3f{)woqpg^+W*SwNG>cJv{W=`bes|`*jRGR4gik+U!zhR#<MYYSMNT@AG>$v=1$=X=WgEHvDNB4cC;{QluI~i04up$o3$)11djs0BwE-mCUMg*EREzXCN%;>Y83hpkGkW=Fn}G12bsT>LT`)R<ZlbZ|Dl5?Bq;oC#oFe0cw5^qR~Z#jliFqP`Nx85#YFsmBp+-LdVg;F4l;4q0V6y|DqZkMzfn*Zrm9+kkqTIp_>T#T8$P8>~es@3PJs4eU0;YHbADToyucq=o!+z;J0xNaFKKY{Z9tbw0KT}pJXimt+4Y8h7cjGGP4S<NsD#qFZQy8#d(U~N%aR@&faO=hoNN*m~n?U8b{3+F;s^i5A*^jaa)6<)zH^rL${H|V=s`}y*z9SwaxZp<oPm)o+#M(YyMKc*)7}9ttfw@;Snou5HsZ`Lr;+FBQKm9q&{rbIvqk0GLOPTyAIyMjfN!c9oZlLjnd00|H)1(ZseL>g5tNyenXrk0jFI|5H*V-LrchhMPTef7*xR%EQE9@VtfT>v)AFq&|d7L&b#|49*{fZ1_tD2Kz)bTR+q-<d2GRM1#|Qf5`$p<Bi+JiNH+@GP>Q%u!ytnd8gE=rk?pqm?&Z1JbN_UIr)@ZXRmo0S3f6O(t|H7y-ds9NZ^2KZk0TECDjPb2map7cT7fTxeB2@$saH6S4=$WA&+@P>Y+l7BK$94DL5gbs0ZaI}qJ(==#c$#gY<T<Z5n9709mjh7Nkb}D?$l_nzQ@$MPnaiL*E9(4Gm<l&KpN=ssMOhpw|Z_wT@6S(>z$s#pu5W>^UebLp?X`x^)+-CuRXcBgtAa2xu;6H>z>=j)e{rW`?(678*mQSU;|?u`94R!(`wVom|gv78Z-RtX3OwzImORniqG-LZjZq|WBHrr6yGW~1S?BPb_jt+YkDU82^HQ5Oxoea3!ArJn1F9^I(JkAlp0J~=4}cZcQ9p-#-{Ah+cbq+twu<4n)E0p=0ZG?rsc&Hjn@Lk)RdEq?74`FDRlHM&{6X+QO8Mmp!9>w&^yH!I+4K_ztgb(4SP~n#dA1`nfdPJXh!TXROq?cZu!Jw1`$6BaIJvz!scaIM0DK-f5bw0U;8AposMrHUWdD$v5de)dLL`=7YA|wq3Ulp@AhZt3x?-n+u`{=KDCT6J{K`Q-#UnI;Ew4Gt-2i_Y;SQ3c;NFQ(h*qruipA54g>T6S$)<M2$wrGns#z1shc{Q(c+V#&z@KC>W@6iKEiq*T=<5v?afRPe+rBK?AOyj`_uZirLUR&g;lcC@BxK4kTpkiE>slQl<+uOUAeS_Wokl0dbJ~(z{UJ3E@t?glx8ip&_N^u<>5gQKW&vUJFF``zRHt+#W><$3+P#8H#YTy!eL&6rWe6_P<V`omJdV6^si#aXAU%Kd9lWa4M`I6jz|qBvevX$hV@6K*JLY^ui4|vm#O@%E2IfV$;!O&pBe&<O|v?^cPQ-L-uo|K%=%=%s#`~gS8?yD;c=%!Uq+KzFIT#sWyU8A6uLD|9I5O-By-PA2K_QOe~n6V$&c<8Z2ku$V;@l')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Rotations(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
