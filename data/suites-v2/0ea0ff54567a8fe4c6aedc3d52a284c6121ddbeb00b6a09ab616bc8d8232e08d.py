
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import issort_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R&2G~`5Dv8+Cuv-Yn)ry|*cU(%0znULk&sXYX&c}Hq99JbRJGJAZ@`5+Cr(^ASK=+`6Zpg%ATsNCCNrL0d(&PfcD%Fu?fibbH=jG5&VF!nZ~60auoMM66<Z)e5M2;G5a#O;#14pE5D%7OdbF;efoc|j0R1ci0h44g2$(7BgX##LwwK}v_4|$b#r;Y@OPFe>5r~F{AoZBO0obp!3bS&6bJ8U6UlB1NJzUj@F)qD@0{=VWfMc9D1u^3I_i*WPHIufgSTJ<03Tw@uUQN#TpP#>+U;TXc;>Xw7_59JlS@Qes*7f{J@at;!WqLhd{QdrIclL%JXpZfTOr3F~4RC`Y?i_b1>|GkC%k-0tKokiMiR*D_g_G9dkSffU_YN*T9bTNx5C3%XXfZu|b(}}1?=C;Q&V$2~1F;UpO6(CZLj__Bvjx>Snki(6v&Znd0?p9|Y+&A9XoC`tYwwoe20j*2%+yo#n~l3!IF(<c>a~TN(?%rRIcrbxVsTssmhpmDOxcXZV^@jX)pHB?*mh>dk$&usJrd@V)huWX30{;buRy{e<{98f5UmuZ?P8}P9kt?-;6ju}E%PJ8UdCPFl_bMTq1fiCq7Cge#vO>NoJ^a0f~_5x!8GfR;tlU47Dy?%yhEL8N?Rl`M^f)Is;BB5e$62YCD^c~JjAUlRhz1=H6SN-tf1AZ806tey(DN1iekN)K@B+O)Yrdm&Jb~6oV~yZY^Sw6=rXh9{qjj#sDWR!2-k6KJHE~ktD9}bu$?LGOAAe6*0#_LtJ&8K!C%F^w#;bJ=(VIY-V`+ggIw&`*uzrJ+zg#wmHI5$SLJrG3PHAQUQk{Co}~~RK^(9hL#&=Lye<7@Lrdqnu@j^1oWU}!3QZp$6&;t4Ov||~`PCrTSohRs`<0!$mk!ouLP;hj{^4e4JFC}new8Frg|ZUG=A*GlR1O6rti<F9GaM<JQ;R~)YqYfj@tSux5uhAy&BqBoiM}d0R?5F}Q(BpD${{-2gI6`fmgCi#CTw==RR<Z-*+Kl<yF!mem7<C{s=f+R8!mIoyOnoOFKu++>xzWp3B%CMj=ejdXafm{<4?PlJ25W;uUsm*WAr^YmNQ13;VIa;wGGowlp80?ai1#!cRok9@aE}pH-{yqS+`}x3N0r8wX})0zAy}Bhh`XV6FP*22%?!#X=fh-Y%6La*2rMZt<efIaKY4$E4JHBkrzX51MPy}c77EFL)1fsON<UKIN>M<t_aP4>=l7n')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_issort_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
