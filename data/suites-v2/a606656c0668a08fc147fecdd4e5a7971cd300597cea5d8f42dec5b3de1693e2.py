
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_majority as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$@J5Iwu5OsD9F$kqe>&hJ+5<f+v2#qE8?r0-Hotw~b1BB@5xd5CXbX0o^$U50wulK!iD2C+C%$wQyW%HC}*}2~6?Z1cVR+xzu$_k6E^GKLeE2i#iTRYdnLdpw^na-<l!W`RAC-#%aYVUs(`+Jfdlh=lTnZ+}Q*Ac#RpAj6`&xpN+%-{Ae;I=$%$Zz1F2~mg72@ZHfe)fRazU$+al$1)7vQFz#$}A^%iE(o+*@KsKc$Fm8qJ%=WVpe5}S80@B5Bijo5>`%$c-S1oaaEKjdda||7%c<{?DsR^I;IUmj1DT7Ga|r-f&$9H94aXzwp+efsF!nz5lqcwEZfJ6^7ZZa`)(PIC29eit=OKnhS3&jvK8SDPSPVPJY>OuOks<fzEd1VnI>y)NV4V2$Jgg-v0OK)WAA2wBcnx!8BjE-0u2qDVnt@L8J$H^wO)I{*=q<+nieX_<|QYOt2`^MW~@;Cj*G4De(v{E!!CG<JitQiHF>HTv?x7Rb={(SK;EI#2=aAIPqMi@Xs$xcvovuzCir<Em1$9Q-4zq=vs3XFfIULTZso*i#mRoOs1;q^?w{Wu7C*O3cBlr0Re-vY<_N41pgm|Sz)uaj4vl0{rWPUB-rD^G!YaN9')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_majority(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
