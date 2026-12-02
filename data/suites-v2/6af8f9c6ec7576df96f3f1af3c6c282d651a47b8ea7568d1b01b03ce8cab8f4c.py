
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_match_wordz as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|GzO;6iE5KUrYJHgNd4nZJ<ugn1nT4;|x@p(n9I3g;wMONBF51aX^$)D-&?Akjsc6zdQcJ|GiHy_@-4+ewtWHYoM%>S(Z{`|efi|5<Mv}0EMI4R5eb@`(#FK$~~0$4GR%d3x{@cQQSmuMSfX-aI*>!E31uLlt*wLk)E1jv|xxEtFeKTm;zNaF;I$3*dv1FeVbE;Ar+@q>dUWQ{%6XOQGAU#Mbo`#^-NPK3PS7)>(@+8cETg=Yd>q7e_65+CN95)^ZH9$Hh75Q?iUHF9lOO2Ti~hf?v1)+)>g^x74vN1drXcJxWXNW&Zhg`TK6T~)yQZy9sUK<i`+E5I{H7<3C&Os5Pr?Sd!=PSL#QEgirG1ZSawOxe9*Pfi$A2;@>%70ql1iP^&$`h<IwntGi<6nPG~wHc3XpMt+)_sVIG5N5C&aks55=tdPI3PNj#fx=xzJapsZTg39xq^Ds)E%}BbRN<B&k5RaScl*3x{EaL#WnHO#X2kSJVVNp{p`>`!h|7jZP0}LNHWa-_@Qk22?1-n?>`SpjTPgX1+Dd+cK6fEG(NNksM`Fi!p{1wz*~TwLDH1Vy`ReQa)7yRh5>3Z3n%S-~c#R~{S#03W_5^}tTp#PZZ!ZtOzN>x77w8@~^yCnxmHJuii^ae^Pss#59W6IYVU@e=HcgJ5o;~B9|C^Ncu#TCW`7ZCFp?6$H4m=_)_-zR;#2)M0VMRL*wM*?ED(NbW')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_match_wordz(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
