
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import test_three_equal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}S9OKux644v3X>lkogW5ykHHJe#9TOYs+FADS)bv}y#*>n!mlk_CbGAB@ukj8c_$wP^JlrpFnv_=vs^6`<<^RJ>PuE)>g<DWS@if+^kW9Pp2Ylq{{?5)^YQABHgx6_;Ug01;!_c@7ey6Kr6RZ`FVJD%cpn+wppv*Ol@dszEyXKE6043Ab6clEbRKRn#h(9bdt<d*#IuH*vFefje9>t*rqcl7&5^gZ-MKTKKGhitc*a9k4ScJiCWSS3MZIf#8&h;P8md=fh*^2DwcKCvAQg;Yu|baN65;APeCPFk*dc6$0kgeRS4?;_VOxnEQ8d9M2G2;z#ykC<LP41Zs9Ilr1*+*GmV9JGaEk|`yDz62Xf0(S|>jMJD$*=(hr$4Y0n^JR$7L0}gP$If9*P&~zU^JY6*Fa&&xlDhxj&UA*m&CLfq);r?KQli$7S2bS)g#0wt;fPR2n=7JHrFw4k9s_)j7vYppae?`yJt2Xf&xPd%{HI#$*08qu$gh~E)B&}u1b`61mNwL?cQWgHr5}Vw0`(gESY|v}=m=Jd8(e$Z1FcxzP;Ag)V_*}R-H_!)n#<Xn`jiXZgV5gH-klQLO2J?0OJ+;vwt5tyR<K$(Dt2-8YzZHxO|LEmA9vP_;s&<JwxY0BdJuoJ2&W<qV>q#8DdXBLn^yP}E){m4yxLx!%bx5v3W9CgzV8Q(&g)Py&`F~jefVQt)O*g5H$utHC2Gjz-j@l_92D_4i`>!XiZP6L+eEKuIAXXa9!K2rI+F{hz14HECX(YjhU&r#tjkO!I=G7cmM~*?)>G!rD!Joq?W!2mbE2C|=LI}aAm8r^As(d')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_test_three_equal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
