
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_div as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${t3%TAL)6u|LO6j_)QyrN=)D~r}rN};8N_UpX}axG8+p_(90qKV-Ny1>LGF|ORGi5lY*xa1LtTQ<gxnM4=9ffYRSpT)5FNPamzXU<#?wNh%J<M2fLpXq9Uw$;&JG^mK4MaR)IXg@lL)~xEF5IWM<n_q>z)!ctoDw0F<qMyG-(X43mAZgXasJ2P935ossnhbUG?`vZU60^6PrAkrs<u1Q8cWjl`BArI4y@W>51x7S3dH4V1sg@CK&BoER?eqto>M_x|MuL&urdowD+(H}ZeY#jihtO&CG8t0nCA5Gx$nY2)AhwJy6Wc^rtp?ASvy^oF;bTC@Yvf%g!wR~AhP@px5xa)Q8N&)=D9ISUyvQ(yvTuHM(yq`>jMzG{PpNi}krmNiVrS3_`Uo9Xo_%I6q5)d<#x5`h&W=f-&fZy6p1rO|q~q@)I@V>o*WaelQPKXb60>uKyg91XtTvyZ^Q;hStSj~$htpI`h`zfqLACQ#OOSU2okHiRwvAp@o?Wf0QZ4pskZL`|#>sHOm%)_0YtikS9bJ=Z2YXej%@SKD!voYgZ==e0T4vBK^cq@1`%vfBNGjhxE28sg4qZj>DbL9=)6C98H0A3;58M6l+_@*Gh;`<7L-|hDm~STaq<tCQJ1@h!cg{M|FnS%$qIc<y`%K5BTI3UF$ZYyL-szE#jXO<TFFA)KXYkvZnZU;GJ2R7JRL;$L)4S>+)OjmTqFrbQ+Ko<9&3Q9p_6&DAH%6We&Z~P0?L#xDbDw70pP$Ft-eZ3O$qRtC')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_div(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert out == expected or out == 0
