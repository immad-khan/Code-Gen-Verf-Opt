
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_whitespaces as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#pOK%)S5MKP;o!BwhCbn^6j}irAKxF+$;tdfNBzOZT#L9wr+*Z*#JJPN_s+qxPk&q)KghUKNNE{FnK@mcL5dVT7K~DI_5Aek&y64gJO;67&L5dH(o|)?E>Z-54s_qA7sZ?6*fA9qR=}qYMot@jAmd^e*I*x6(Nbik$@BHVDK=w(Hz1k#O?`hr({vf1|>&A@+7isJoTTG_R9^HQfiN8xU$bN#yBW-DUW%c}pi)*zi4daJCtwI%e(Hqn&npWuz@G*FKIK>9G#6S1GI@tU2VDIk1-u}Uzd+v%fg0t7(X&V+d%p040=<ICY=D(IrhWFpDVYm5j*Xh`X>220Bo3~n4?+jO9SWQ03o4|zwK~G4SHOdChJIpNZAQ}T>oTu2JOE&8c7m;3qU-i&YI`e(_B(#pJw5F>abJebedXK@Qkb0$<?_#byt#+Ntb4Mfo#<U7Y#0f;iu>Xms(U;|L*Sa$#_8Q{IuxJ)1aLDM=zJvKZFz_L&%6TqaDgkp4&1Z!vS+c^^A<sE9kLJ!Nn;U@7nNgV?d=35QzoFBp|G11A-5HS(6KdeWvRW3M#klkvmPHGw^O;a5hBMGVE%e8~3a#a4u-Nms*s&ELj2Cgy6-9Jz2q%ZL<UlRO1C>2Zta>S9RWGEdq=t*Hr7xa3Td>Wvngnf^1*_nr!*!pRd}1oRZO&xN7>>bq{d(7-RSd)n`P0Pp!D8-A!DJcWzM+eeS`t8prF;!7S}g*NDuidb05+=egf0g;NSBjpk@+x$>enJO52GF`_@CAzDaEYhid=4Z72z@}Cn{Y*w=RKOMFM9M<GIkMc_)QI?>fxJjfnL?d~^-XTgYZkLHzS+3@TNWVcX~Fx1ub_P<I{IpOsiplW1@z>RnCEgN(K9E|1J6>b@ybK0smNKyW$fqq7-PTTrV)sX)_su;2X%78~fr0S-iZ7eUCIK(Rc%7x6ihrVr3B8(DOW)~8eR)eLIRt4Y|#tCh|(H*X8U3txVDK`$?7wQEp9W7M)B_i8cWD7`o*5amIfJb+IE!10Tidn%G4>`Sawn8h543y3`rxp}Vl`q?OuBlj`XL|mN;Rm&^*WOoaZ^;@J*%FMn02ZV()SakjOaqsz3`q6AHN(&OR_c4EOVUesALos6bY&wSJ0y$n%6(lk+`u{%G=s#k=P#8RaJvQ*<Xlxz|U(U5+O=&7IxK$>%u2fY5gp&z9JarL<GcmH=2fm$>`8NC*o-sQ+tWnt}6LW1bBiA6eo|bY;$|ZjCOAZrRxaw<J8SeLAY31rAIn|TqD4OE70CBy|4>2EMb*N^A*k1@EO&?>d=3>Q7ldIcFxw>iU@^)CP6QEDf%>(@2tk=&5p{|y(Ibncum!IM;H?y1U{DueJ_#0{6cu{p?*K-PNvL7zL<vZ>ULSROuWJ7VT{tUhFp&uU?&CK#BpjCOD26A0Ox%0ZO-c{X9QdtE56KqhBCVh_W^^{jUO<5OxfqSpJ2uMEX6zO=cq#cQhx5Cb4Wc{kDLN(G40hb_CiqDTg&%G&0#?xK&=^5~8>`E8Rn-k_qLU9w$#S2W*osmGp*Gfi=9N#i_^$p^w@B9V&7O82F5eIA9`<6t{epGJnnw^HZ+otc(A!8-^mNNO8(i6^krwMl)e)~b+my)hPI7QPBXxD^Ce-Srw28&&~01ur^b|i0hZ2D1=gwYO`pL>5osmgZq{np!WnwvN2KE9vq_|qd(e^#D@d~@nCdwxN2WDc)G^RV(O3XKO;8?8&fqYS^bOrkRSLtfJ3uc*2|xzK+Q5{p#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_whitespaces(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
