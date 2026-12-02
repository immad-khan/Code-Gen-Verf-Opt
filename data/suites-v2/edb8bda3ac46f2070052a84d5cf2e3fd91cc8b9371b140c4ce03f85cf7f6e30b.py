
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import square_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${sPSxD4j6vh88x$BH;WQvlxHSYUXj-!qmLRM<#mb?C4N(~}<NogaL$fEM0(4@>FN-WBVLJ&$K+Mu+CEU;4B%+LqJBEK2Fdp=MfM)+~&eCOPI1$7OQB>9`@jFx^)8!vrSOZuM(wU$#8&`eNM&|=UEP6vA<l88#sN)k~cP$fCYYK=mw?s@yZZoXw8nY31<RdzzF^wm?BgHNmXYDk;UwIhB($gq>sK2;!5S;Jn-Ydk!#D85#}wI@}<&?YhM++>JiLC|WK^~zq}DVcrqS@T$q)QWF5uQ=^yVXnfo3purL4M8VM(!S_`)}H96`^aFgpOt#tYO^fNs*-Enw2|c7Y_{TVi#QFqC}b$-bib9baSL*2IgSj8Yz}3qZ6mYdw0Cf=r$z;bDo(FYA(^Z&Z2XPcmMWn|G1n%jLg7%&Y2%3~&|FSCb2fmMahlx}4k~kcdm<V%kMc$YfQAx%U;>&$)7kA08pdh&yeYb+u<7K^1T2^cS0dZ#8xOhnysQu!*HE`;B$HE_!>`Y+=gkF&>2R(ciZg@O!Eg`3*B;jjzN@geI&9t?v=y|L)0ERO=oUe*wVQ)xbK2kT2kJ$>9zWn)O1`=<Xst=x-34try=LrzZkyN~!d0=}KgBy!l0(T|IM@))x`a#BGKUMfqlwnyBultfoh~E`A%_lQ&|soXMxgl18rp{pwnRIxBEv?OVRhSN>sPVGF3K<{-1>TQxH1EW1m<8{d3OAZ=wL_M!JEjSz;tfGA&of{CIwE|i8pC$xXJHX+2z9Rc+)QYXW@{}90Gd}9d!^V=|Ha?7=kvQX`Sz-#!rZOw{q=>nGYHVar&`P0`;K`r+%ZGBfXY647!cesWHK~j#EEvEa-MlL;8I|eaTlb2j4)-(Dx5ClJb7Dz@^5q#=*zt&wUUZ2XJl6jYT*_aaxjRg$&W8ePs<=&uPsfTF8$2y|q{trPd33TSG0*yv8n^4B7^-;RZpQM%^B|!#9?-$bWu$PA9f-Bj0u7Xpuov_w__xC(_nGg4T~{*F2~z(bzH2wL~3sXpzB^DUZDKcM-2IhGv#;iwr8FPyWEc*>LLxf7N?12ie9j9gX8?sW2V(ztkjiu(=bLr2P*QZTIv')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_square_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
