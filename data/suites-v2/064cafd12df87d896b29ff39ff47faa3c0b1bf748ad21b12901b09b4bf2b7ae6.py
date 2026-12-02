
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_digits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}41NlX+$6z!gFhGCIi7U5tN*%AZ+i9r+v1i?gHV@6p<V=!Y-V`Cx*$+$%?#ze2)JQzjx85VCIP;p62^x%RhaM1#Bxfxl;sqSf}`cXu>Noq*--|D^hfAz>YK@c*f5z+VKwEI>P?)$I8zoS@u3z3)|a+EGn%uW-1JsIyv3K2*)yC39RdQ#pWds7w_A`0X%`aFvsY7CXh3TEHw^?F@oJ!@(6Enb(`mEIIuk#E1X^X&da!I>$7MNdqwwWFe7M|t&)gV!sQ8;FOE5hm!*p7NZ{qv0)y(|d2`$tCs4L`1vE>N}<HvRa}ZNBmjck}5i?V!yiF7BY@@E5+v8yN;&p`l9j1(<fgmb%(}W4oQh;?PRsGZ>_D)d#98z7DZZ%vWnfIXelYIcY**<d1b<V+qL6u%3IrnZP-3>A?U=ATod2koSbIgx3NkVlsK$1j$0)eLoS}GT&Q##s_*qzPmUlb^vPg2G3KT*r&LWSkyukazorl9Kdk8^0{ulklNPM78#Up^NK{u|R}DmRJ`zF2y$dQ<)?kbT{%Jm<-8?_npa_V&b;N72m)wCW@>%6jFQpKzy91qPM^-(0jylAgJ{E!GU^Gu4cM(SG)1%ennPd6bd_k3q=2V`A{uXooGUKnx)~H>ZzaoRW4LK<yT>(U_Y`iReF(5I;pDGg=wKKq)199%wC&?y!)2}nofXL{aE)$tTtb2~H+5r*rXr1K$EBjv_=T(W(?>4%Gq7uJr)1w%fna8^z1Mh-f?E5~9{al+Yk%-p3xl>$`fW3}@CUzr|nnrPI8MLUzXb;3FVY_@gUBWQx44<Dq#Keu5^dlxev>SW_;ys6Wr;AWS48O}iV<Zdql#Dez(RhhNOdc*VeW=g0R(CFoRVrOV(DH?L#|0yXvwRHunRAk@bg`jlBLCzgnE9o4u4wfC%g^i)!CzF-Q_i4XgG_Zdv7*0hZaNsgP9#60zS|;$-KR0T^hsq!kDnS_c`RF0=8A$bI`tU4Fvc$}273ppQZnd?lnVaO*M*&RbmstKFl(;oFG=8UHOGNLeKvo7Lw}{=Y@IPz;YA6M9N;2J^%u?8?<m?4{_RE3PP=Uu&A385vxJktU_omh<SK}w5o}Jg=UJ76EK*v+LKiL@UzY@W{H^J+fXx)i)!Ll7OqZEVic4P%xnF6MC5F}c7HWB$wWM>RjsNwizI(95_buhhgEz+jvYy0O(I<=~BkSxuA;ow;^$3P@khOG2W%M70n3s3')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_digits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
