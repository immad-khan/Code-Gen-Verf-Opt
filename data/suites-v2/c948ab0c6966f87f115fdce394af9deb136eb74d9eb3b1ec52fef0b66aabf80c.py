
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import odd_length_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SBJ!lj`6yDpr#9X|KKc|q3UQ8$cV4+}ZBPS?W9a<<>He(cZQBbfDwXhQZ3JVd$#!|t;B9#a>8VdzQ5y2{>K?Fff%-wnKjXOVYW_IT;#bowo=Iwjm``*v&$Kz2HZ7O~&^!^<x_680!9>Y+AVXQYa(+%)T0&7XpnDG_*t~g!e%U~GM*Wi}~1s4r5ybQxAJmTzweh7bwVCeS#_z>&@y?DF#C}hA%wg`_X{H=a`7}kFE*4R7@Uto9-!z>KXVc5FV?V7Lq3$oV0tOK*vFk6DHzhQtku>~0Zz%bp>j)S7fDog)8pv4U6KLxYdR19yz;~dNmzzo$p7;DEzQ-P>OQcKN8^_2NZ)xdxqD|j)$lN5tl9fOh7Pf5jecU8W<oUXF%`kV0NxKyt$^`1!8(}1gV3GU)#J@+K;W4Ai=c(%$)Z&+pD3dBhQ<xqfk6hfRdVaU*qqw`-!P8oqJ2s6%F@Yhp8d@am2q`(UDE=ZTZvMgvA$CIs&<BREWTwu>invCW0WVLTIw#6ZWGGz!s*J6rCe((ry+_SvVkSK)Wabt+SJs^yb5Ic2mR0jt@EwD#LC%rO7QaI1YB##h&P*P3nF+G}MMY92BpanaZ;woF$p)$N6PMAn4z3&#BeDZQ~%*Uti?l`aYBV&stLxO^~hk)|At$_kX(4WiC=vzU7W~+&c$R8_%10n+EgcYv+yBQyk>blDQK=ZYu<nYLHt|}ZwQw3Q)M0}DGayzCqAe(L^W}jqm!<+aP%*4m?Z1I{gmzsf_*&3^B2(?A-V@GK66sax03*g%$FCl^{j*pW%Aygh5jHh^vZ7EVOD^L{9-UjEe?jhLKYMIfbstif3u7rBj%JaU+5&6}Jme`Ddp0gSuQt~qEFMk=)%;0mKz$4p#wKh%OuKMe1i9{v-6y@a0Rrz|n(Dfh%pyVTyt26myHCWkkRhD5>jwtVxs{_Je+H$M+#WE5!+CFesz`hy^)Z>Dl6kuqY7o0KEGSj?Z663-f-Dv?u%8^jT3<<JXR~$-av(@|KD=l^@VDj5U!PWil%Y%>Ql;B+}<OcJN$ZtRTE5^<n6?*!L6}y2|J(-ehVOF>h!q%jvn7Zd>9=ad(SA6P{>OZ?q+9){3GYLcjexud$Dhtdo7p3pA<xIRc03>+jPbQ=PSAJ2vRT-a?(2b>!>|xcJjYmxvhE~&IcR=-hKNA6UbI`62jpPR<N!Aa$Dzd=HTZ|>_d|y!btPYDI_JpPh`ngDT))(9KD@k2y>$?)+D!bEhmLpfh$A-$*eMHw5)*z|jc2m5!R!lmeEu}N|wM5A8yk@+Yh%}a{T>+(f(ZSSTx}X&jpqkWsu;x#IcD3Y8*9v`tbj5fV+nblue3^;=w3v$UOa+F`gxriky(>|s&dYpG?trJPdsXJWU66FfBI!vJtI+Z|Q>0C<i|rdscX_{Ppbs9GbGlR)(bNKA+odIPo9;zXv&AbB)q6YzY|spR&#I}Rk*R|6sSf8#Gd2Rkg76xBg-(|N!mme^;SKqk>@Qxstt&KXa<jhyzjEir%-ZCv+O0UarE(-#G)?<{HsbztR+9$h->cZL)gy*p9MGWCc}<NnsNzvUD{@1YK@BM=|GTDGcv13(AicWQJ^mKTpy#)>U7zorJ%DPsR1dHV82b;S%EH(')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_odd_length_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
