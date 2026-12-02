
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_negativenum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SOHUL*5MKBFKzzYw-JlzngVAu43+lmez?hJDz>9M5#%4|=<H^K}CVKD}C|7@g2M-?I9{@jqU?K-Y7)4Y>L=@Mlo^170SNC+!>K=-oepJ`v>*}gzZ84L{T*$2*3IEJjLK0+w<U`^e^m;w-M@WJieC|SP7)F0V>jd<zhpn0Z@)C?yfgFRe9hh|#THDYXg4PzWT#hdi^H0Ip8<;f(pXY%*gT9A{Vc&iDoB(nM`lf-$qu((e85jeCJq752mM_%FK?_I#1Ad)N?ZMuEfE)q|nfLr6Z1z=E&<7*=Ahj=efoX!1&;kX65yrm^J*R;HL%#uBe*%Ay%-e@n4z0Zr-wuek2i<$|ZWF^!M*Q;EIxEZYJJ*$rI}7mJxZEYW2);s>XnbL!EA$Z#6Z&*6!SB^%w=)Tidp9M6$^c@BSzMNU-%$}i;jJb!B%LMp3X1)fMyzatY>G%iVS<Qgf2&Mo10wu$eMI<eBxGd~SB?QW1LQ1_R$pw2y#lha3RNA{GY0q6OiCIxt>OR?tm0@bsVh6Fs>!6acGaj7>1988(Wf|m>-ux1K~f@saB9p~4fIt*j|Dkjx;2Z0qpm)PWF?Jcb(?t7ZG}OQUe$QLk<#@=YLYgZNsx<rk=>#|BwB+(sEpnFh?zaa40R7Rat$|EJOhYLbqKF^sTH&T?g^JuA@$;?qGZLM#+H@DMGbT$_IaNYZoE2kq|=Ru4pk#)mO2y<1#xI3YSZLeqw(H3ho#u^7Ul6)<)O2sk9VQgpqmV#t~^?l(R*7wQEbZ1DKAaU)fZGyBKV|0P;O==43JGqNt^hy$bZMhwhFit!7AgMViGPR7$QXu7JacqOvYDDPzXjd|1&a3#SQnRP<)PRFYiA|4AI*Ce2ZE9kQYrJ#{ut4T<9Tcydt+?q>avkxB|K1B@vM=)jZPK!EqOl>$7gfQE76TWb^O?XG-!T@6MAwH5H7^L{lW=)*CgJ+)!DfqpRdUo9_Ax=39CNQX*4)a(LR2J~_Iwc>ONnCs-{#-FW@trFxy|lIa44D&D<`L0b|-tg3O~xkLyNA6FTqk^}P?65)~0%p(<C>B@tkT6Z_h)8*nQeAi;I^LTu<J$rk+J6L%&@*ueK<i>Q@@utE$k(Pt52eX~g9!web(wB5Y3>$ge9V>H@lheypss7TI0EzD?k^5v6;zdugf%(Odyr_v7Au0;db@e%~;T%JwOmPflitZhOVwt{=$g<`Djb}>R#1!g3S%IW2K1zs5OmTJfl=s1gQw2CR4SI&nBE-y8Gy&lwGnfoGiLu7}#)Ka%%Z^$+)t07kH@YQ1=b^r8UnB>bNO(%;u(9EVLs)2=0+c>c&?8<(HnV6UW8RkZQee+c8qCkq$aBcdn)51eo`xtP14`32HIGPCo)L+x@-0vIf{>i*a>-=0QTAkkUuM2yzBTg|U7e-p;cx1elHMB&KyDNT|2d5jd3~Drc%-J62e#t6W#FN!Bm?+I#LQn8IQb9')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_negativenum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
