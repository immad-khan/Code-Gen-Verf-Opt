
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import all_Characters_Same as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}41O-~y^3=NPEN}x&8sx%y$w4z9G?~PLqNGKB0MwN12iBcqFs5Imdek%N#?tJWwpVtFvF44?*p6&N+&%WHYTCLNam#ymWsrz^Rc>8dFaZzvVlx6uVuG-h-V;K*hTj^w*47)^p)h2^WIPI;AtNHAAk#_o(eb~fnCM}=0DEaPK2h4Qj0Ro1==~x`L9ujkhM_s$-v35y#+Fj3O^aHX#ha^1NFge<nW|$Ix98G3fo33|<83My(nic@jafx#MjJ%Kbgc`ngJSn1m0CJIz{d9E2v7eTIuJ3p?*x21&xLj!dJ{gQe=+~nLSBsm~<q8!>$rmfM7?UO&q7Fh7rV(J@oygsH9soE#^sxeYvKkG_(nf^6YU#-2()JuDq}G_v$0#*6;Ys^oGpT=c#lodELI6Y_Qnp`45{LVl)Jn7R&_zFpC<LS*(;G=)Vq=QC*@y?OPeR0cBhT~A{)5}_%ro{!s&EAw9Yi1lZFU$Ym#EYN=uhP*Gu`tu1u3dZww{L>8a~&|)ji-x3k(c08FqbhBlnak7bE6H;%YWu=LG17q%f;V&|U8lk}WGs7ScP@i%4m7cIm5z8t4bZpG0Z|$@cZ=+}Kj*>bJo5CjHj7HISC)QMLaMjiH|K$=<BYW*FOx8yK*Djx&R)yRi}0*=&<pA)b<H*v6<;eBX?MefX+4qD-B@gJ7rqlD(Zhe@niuOXk@$^T%(2p_mZZFBROfa>-qcV$#Z$sm>!QFG=4%Uw88TlCM=Y)*5~MT~RhlTXX*ph_!b1')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_all_Characters_Same(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
