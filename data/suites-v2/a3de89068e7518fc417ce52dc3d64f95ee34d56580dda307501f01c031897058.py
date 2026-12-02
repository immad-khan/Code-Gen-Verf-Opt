
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import rgb_to_hsv as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$`zi-n}5H?M^5P4$=8*3*o5fV%AfGROKLi{K#5`|W!Mu0+6wR=`J7WR&XzoLHv0;vePWcA9%6!M(-e!RPP&mNpq^4IU~yYKFvbNx0+lC92lXZcYrmba6Q=C;)-llA3)*~_;ZjQg|t<uF}}+0Wt8@>YF4L(EP0_@?_dUSTd?e){v};xI4ozA5&eTs@bV`oH7Nh%HGZrn*5fV-nl#`ucqzV%q><k6_ME1*QT_{iMWPo)|p%cvv@qNp;N7iVZQT8r#EAK9XnDE+4AF?AXGfZhB3FJZTHv)O>m>&+?1#0RpLR&IjM>>rr0*{Nb*@$kT@##W>wom|VdC1&?jts!z(usMcYgJ`)dksIPU5^ufTwr0iyBU3okzCX!Fj*TDHYTp#os<(W^S{Ub0+Z~J}|9-Zx2n6ApB%qm|uyMGKH__~EL@Hmg{$inm(*%Gs;uiYp{_yA{!)(e;q?VtRtT|U7XqQ@ru=IYaC9xx2;1(l}~^#QFfA2%BOLrlg36g(;h=cul=z2`E5nST@*pGW31Zl`soVbpwZ?nHK$-*bZJ&WC6|>g<i=14R;kQ}e<8@iAe)Wom5TgXEsVgZ)D__&&8XKpr*^hN4gX`WQPn*xRB$vuQgYFrJY$L$E%K=QvuQtPv09&I?O7+;gmdCYEkc8kW!eb(9B+B<Gvv1N57Irm*K*u;+{!PkHip(Y>8DK#1)i>I2a~ZU={X(4#aqSD%Oms;`5XYBPvgeLT&}SM{~<dalh`nP^bNF@mQLK;1hJ6ifj(Hm|`4gHS%Af0TLc=OcYRv|_{a8}s$FokxpA+Y4HK;Bh_^LAQ~D=`u3f3!Vo4&XT&x_aF6qz;ru}_D|6O<$SX}N->|$qWe_T^!zA_5%o#l=Z3E{l?VN%%|wiio&68n?MB)Qc)kwKUg6PvVtEw%bRC;_zSjH(sl<Li@MD7pm*<_J55$be-%x^kPR{ECO9RxJ#)kV;n+I4^b=ODsDce6gRz7KjN5kNJqxqnBf^$@!cLr8(14W>wK_0Q|XWN!;sKGim?$OBkO@GhQeha{N4E22>au##3eI>mh_x69P|L}t')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_rgb_to_hsv(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
