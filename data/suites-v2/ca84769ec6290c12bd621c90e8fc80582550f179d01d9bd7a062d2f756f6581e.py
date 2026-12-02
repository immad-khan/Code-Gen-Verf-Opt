
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import jacobsthal_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02x$95Dk5S*R$7~YahSi*%Imz+5Q4v&lh57^`kV|?1r+P(2RK9LzP;7>rBS*c1=-&co~-|HT!tGlXOGhUoelH^cxv7!EynO;_@Wy)Amy)@V|qLyyTmNjZA`Yp1&R?ET)wd8rPV}A|fFMc+af86&E>t}JzbVn(#qBJP`!^fESQd`|urn(L;RR5(|efZyq`*HpY$=^X;eneFl<n>(2yAA)0_K&)LWc58NO#*dpP*b(hNxz~(omtfP1k}jshW2I-YU{fh?rdP^TT$CKZt*)RZMH1#TcP$+Xm2Sh7TXr}J8@DVt7nqGg}nYm#YV^Cz8z{TgU0TLT+#IV7E?~ZRi4nOM=WZnt2}8ueJ|7EYfQSMNqybS2h`a5_Gn*o;Dgr6`@(d`opvW=oZ>wYrWIz{UK7#VwU3by6Vo9Q!g<Q&i9EAH2I#dp0V6tfH)AA*|Hi~HrhM@wrY<55-i!AO>U_p!k61tJb{XAvmwYu-yr)t;nnlOmQ|Tt$#p<JOzwF<wq}Xf0y^GAANVA;IEyTM3eR<kNN>LvP%Ef*EP*6QiJ;u7GT|2di@|-M>rAku0=0#?)e?xsD?KtOhP49}IW9lkW%Q_9N-=S}qe;VmTBz@-a(XO!es2A4P7W$6-pcz;hpr=z7%oA=T((T6jRI+TUnWnlOaa4w$xEkC;n8%yzQ%L6*{qCX&`<)1|udPmLQ_e@Zuh9v`vSD)A9QqY5KE*W4iRUdf^O(`yW@SmK+FJ*61eS51bDHt1tEV&CzpaizU!fDhj79ub;{T^)td38XE5UxeiRkfF9!}`#1CCl?uOg{ohS(pSC!ymVgA6cp4?0@4-<sulcfynBf;TDg-nD&DU-Z<ZT9%xiN~Zn;dN)k4')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_jacobsthal_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
