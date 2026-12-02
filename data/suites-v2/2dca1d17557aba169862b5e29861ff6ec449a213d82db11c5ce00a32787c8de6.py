
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_remainder as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}42J#Q015WVyHY=|SAoIp_`WFd#xLXeVz%DEIskOm0}B9SJ7f&(dq|3G3TB?SdgA$|ZtG!)QXLXnD+0x1O&g5pX_I&S9V-P_sO4>yyu?|Jsk+c&eDv!_82T#L>c<)25bG89iB%t44DEJIj@Z~;OG!uc}Xp8hC;Z^AN+J4z@5imJYD2oxk7&r?*kvDpo>gQH%M9iOfT*}~8VwOFFE?M4j+fdV>13Xo|K&>cF~fsbxB5EztP2T|}*MM+AwG-NS7P18V}fkvuIQmS)pnh;Sbq#>fc3LOa(K<)Hd)QO6^(f6qXSQIUnzE1fh{$=P`Ruo@2w{=l7EJ>JH7=~)XI|KSox&xlXyV%58=#|~9<B>SDmeojzVz#_Eb%|i;6PXJG=6YO5#U`o56Vov=t3E8Gb%`cA!zNP)KIuD3h6|GWHDK%T>qFeziCFutw(pY7pEa|p23HvyN!Ke@E87=(i6_$lvDsQ?HBOO#s}4)yq<HbJXWRw7n1*n<ZBpjbAJ05g1;cUQOKybrc==MLu|1us8;=+woi3{$ZB3>b4Tgx+t#dj|3L|J1iMA>DPWt`lnmN}*J;UEbY#ki*^_+Q9pmLiQ<qmki6Xg~xrspP}O<#oOyaQUM21*52EdKAO6;A2exvpJ-NVBKfF`-VDD$P;E4m)PfRruXLU6vgD<EyOSbFreF0nhIBJl3{dc!+$?Q$rF!eD`pkOy_+u04LgXCf$t{J>Od<C2-B?Jkp3;kwCEGBP0_35G)agVXhOkgJruIh9Z|=cQCnbI~xJhj3A9NTT$+jsC!g*Yunu<_=KHu>+NNak%M)AyyRncc}o8H5*v4GBIu!FpRX_3T_-lfQ+Sl-+xO6ZMZl~NwlCWILX1FF{ZtrYYd|UG%4K<$^DN<STI4=*?6O&G+DUN$XUP?6%Ul5zyP7RGRAG?jI&WS{?kj}7_g#;%f&{j9*bBO>dxrn?s(uZrFs7?cRaS7nZ6^TkE`C2Ov;GGOKxus')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_remainder(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
