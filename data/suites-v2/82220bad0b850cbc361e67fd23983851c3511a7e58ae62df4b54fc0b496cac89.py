
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import empty_dit as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Xkz`($u$$Xm;NJTRPiE0B73~@sivta@fFG1XwOi(2V1&m-3R1N5cu)xKTMLCc}F=e^2$fB!ZLsNs00b&LOj|+!c2o;$ABHkaYD5fLCd2srGu$h?d!4$z|FYZtw&PBM)WyjEskmJW=GP+s;f@&#s4K6*rcx@)EAD1{~X%&~L*i!}~4sAd|aEsv<W8y8w)L%@#KEIgK9e*+B<(K?ocg^$kcgf1c?Hqi;M@*K+<!DZ<K|yX7!e%pNi5P#OLwc6N7mmcal=zH|9xueI!ye|?MRC;u#D)~U@PK6#aKbH82N4<|LK8@kntmZgIyFqf9k<y0O<7hau9_jn4$=xy+%BR#KME4z5=`HbA9KX{i;sY-$We(eZR3-}U*=#7Q+%co-!LJs)WS@o<TT$%tJKJ?O-QSdZCJpGEF$U`SE#o~zDH3(c2VvxuB?*4f?_8p-!QLV+$ovKC7JnoiHSv(#Mnc)VM*Qkki1%rG&``XCO7RPQWF4c+3|M')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_empty_dit(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
