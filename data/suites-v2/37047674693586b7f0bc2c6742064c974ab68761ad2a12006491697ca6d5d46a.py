
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_literals as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZ%}(1u5RM3xzffo)RP={#i&BJCp;qb@aj=4lWTB|)tx_dOY?78@*qBiK6utG`$`j-j_SD_Ay*q2q#-_LzCt1(V&o?vQ&gQmXtJQYuw^RHhdi%NWk;|(=_d7YE!Sy-ugP-Kv)sKrI2}T|zA%A^#9Nmy!aJtLt{OwMiik;&X@mS@LgH%`RFdUK-&pRi_gzvo}T`G27(4gz}uBb=o;ItpI8M(~WJm8yXU8re7HQOJLY0n#mq}vY$U2jOJ#~q|zj|@W^oS%wU*MqY&HZ7i9&%98vB_7*A&z~Ayl7Y&PaZMO|2<^;Mf7A)vuIoTSDPsuAWu~Q%l!htSiLmuWvF18*6&28H49XgsCp#4_$bDr@fUjKLqg2y)9;$<Gu-Qbn*0#!5w85O-BNHp&8xBg0ruYE_QmY9hVP^k=+V4a-XmFqOAqUEekWgN8TM=#x4HwloM}60kuW_Gp7Fk0pwuDzA^Q8*c2+sJyx4c$$u!uJW9`B-##a38!11e0js=jd1XUg_06va?yd=WT~cUq_&M$2y0X~)W*s*tj2!8@mvJirNl=W(`FoC`2cqXN+8onV(uN!5Eo>za717eQE1By}zyS&Gu=s6FA7#W5W=cQJl%#VgK8=oA!LYF77EJHs=jylzTFKyNyjaIBskC|as8*4V?)VVo;QlTHfwgXgQM^0k}oP}-rer9kbvPTFr+T`k8iQ$HM*UEpRvsiIwmX787M3p+kmnNl8D7+D<-Pn5@og*MucEU7iW0EV?#Oj9uKCZLiCElb%<OguP{UlovbBY!$YrRe2NRw#8r)`8}Q)&x0BZ-S@|aHEO#@#K#Rv)|5IeUZSHPrLv!s=NVZLZ+$jk1UhOT#}7)?3+LG#*$X|VTQ|Q43dN8NGnw#2@NJ&s>>B@q$Slz4%U|rd#8G;xCk?)wizE<$Uz@RRC!U@294Yz&+)Zl;pu<K@jYpC(j0jx@w!i@^CxGg8l<(vWHy&KjeOC?&e;Y!c=5sM9ZFcvTt(w~2b6E`jf(EvsieQ$9Y~7JDHys8K%_0MQ{Wn4km~55Ww>W$$WoNGi8MQ4!w8%Dc{6^%n{icbRj{L(w_%i@qYC^J14H`War4)bhThDXWeZ0{`D#Kl<BQXZ#UDK8Uuuk)$&T#|TpA15?KyW?g^-O5r~IZ-!|hy~!REtTwJb^Ev(#@P1$`)|t>SLW2!$M&%dBJn-J}NPC3StIHub31-~tHa-uZY&CY?=DiN?PLYAT<Ty3DHxRri$25AcQ*9woQ>4WP07`MIVb5M`S?3R~1w0YJn}xFZYP<+zf)l0xNLGymU}aSr?ieX_(R')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_literals(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
