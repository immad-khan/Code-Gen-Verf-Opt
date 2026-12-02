
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_equal_to_sum_even as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`(#w@zG95CG66m}qh~Q3Meha_U^sV5s;2Y?B_T*p8o}vjtQ@14syJBtnOPl_)@9(NH36u$L7Q=AGuPj%M!6+}Yh1TZ%*?ttqjj#K&D~;xRPzrZkk1c#Qp57Rn~`Be5J}`NWD*DJn-bs1dcGHq?Q-P!(!r&Jxs&%1{MrKt-q%b)z0;X(!f%>cg4AMm!#Wk5!Y|iw4mE{r*uULS{1hfHF}Yszej?3&OEz8nM63@`czWHNO!{A@&ueqa?cfoBtkGaLg=IY<`DWJgi_F-H<uM)Z<}A`Huy+R5?cn=o;;X70u#)xpX)s({Fl&O<d673jIQt+;)`PPE&KAb0_E?{ifzHRbpgrp(D=CGRtQ+amcwx^ank#Gu~%W-+XiI^AoW`G>;ZISAZ7DtYs6+%(=?lpNO5I6*8YuKONS%doGjJF<Bqm-KF18^aE|8^;f+B54XfK')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_equal_to_sum_even(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
