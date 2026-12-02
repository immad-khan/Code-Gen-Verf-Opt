
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_Index as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@sYfPI}82;MQ3zTwabcL2uq2*G!U)mK)xfL9vbfqu`gSOnurIa!%ZWEZxye;Ua%ghod#A~ul7L6gxqKLX^Bq11`_+tysm}t<=kVTEj60`^No%gi;%8x_xyw7=_=Y7xlzOQ$NDT>PC++q3tZL`r5=39(3!a++Efq3?i$4L$sE%PL@M--7rpKlozQbB)D)%TUp^q;`$Y}&%l&m$nUc)rE?DT_dQnblX-@049?`$&m-{fHMCoWd}rzUPSIaIm7)FTDqK=;4tWdYBz|#QX?eQAH%?@ln=ixx`M?igP-aK*ABCFC&l$gnY0>AX?<dr)@M}>gtkfN`+8IO*#MgmInw5=N!vq1A<y|8ZRaS(uq_f0(zL6d0VWo-=4v&fe=&EYz*66kLtr=PJ1WQP*DpG9ZU|C<LqN^RVQa+md3BU{NvhP?T`shW4jd9dGx7<J=9#bROI5SgZV5@)t=`@k8g1>uguTIVpl(y(#EmCrG#{G>o&6s3Kybqbuh#fsMpHBu)Hdhfle{0)6g^%ch|8HhO6C-Y3-HvulTFksi1O<k#|trYnQ~w60;c!k;@=auQYEq+kkn%uYdbF{Z36nOghw~eT(zP+7E!(m?t|a?-V5qdw~~&c7D@$m5q@iat05%*Rw}*yewSpV$^j{cw4KQkHdZ1*7+r-R$G^27G)l&$0A?#?_&at*qIa0RIfM9<!B*63l)4XJztNMH(gF8W@}+!4K&snO`{y*-W+9MQHzmROE~T&coW2-tjRm?Nib6G-<@}&Pqi+0LPjf-?%&0qMd=k0;2w{3Z{{^xF{1a^J@48H=QgCkO)jK}v$3YVYs$;_f?hVNa{nKQ;F@d6a|RMs_$$vHRj8^8y>Pb+2xY^ra;xjbvJ6npCw&#>n3H8A#2c)gsatXWd`*p=4GxD9E8LG`5MMl!n)`AV=AbVc<C7}Tj!S!FAHy3V3wpg$cenk%^#tU}#5IGkxK<zAuY{U2l*2DwZ|ZIp<if;SnY#M9#2!YK%Rw&zvCxMu-XTj213Zz&8@hf>6aij?Z~+L)&)N1jPrDSrs10CH_pINyyprkyhB<hW?x!E{__}lv=F|nMxOJ?gW%DuUPl_1m7sGDV;N&Sbk-d$n^VefviXUqm0M<Ub!<B<YEm?r?r*W>kPnf~QxC)<&`}3CTtx1YV*po-W{TiK>UMg4Fh-bNy^1Hj#YzKedyP(GPTw-@qsm^rhY!dN|%jiCrrT<3#*+ICb&=s|Jmi3{6*dw8P&=e}Ex)_Wn(fE4$Cmm;ipM!g&<eDqf`on8*?+pPbVHxTzG)qN<+YzRDZ%J<DQ0=vFUP|l{$Fh89JMAVWR2AUioqyt)v`Rg}P(#8w>kZ586Ut~@OQyRjvhPfIiZI?x1>G}2%3mipo>W11)d9}=`+6RwWpaqOLn=MxU*m=BpTwC^8KFWvi&Rdh_1eUS5dS(6Kzc)gvUE!QTOL*!4W(i@(4pMS>&U=NV?b7F)!c5psWU-0VtNvzBOJpb%zi9n(%cJ;D{h$=GflxWOCLy5Nwj8AOQR>ks~=BTo4x>*rr_PhS^b9`g~Kp47vhMRvNSwD+ui-#6!E)pJT&+H$%(;YDe=XY)2ULj{z-g6Gz*n_-*VsYU1EtEkgDDg8UF*3ln)9')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_Index(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
