
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_charac as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02xNlz3(6dnX*SOUW$`zDY88YBiG5E5ccFp*@&2?-TFR$4`kEGcC=67D9bN9Dqaqc;<NfLHtpa^hJ23cGu%tG-vgI1&^uL#TT7>Mh^<-m5-+naN}(t52)EKf7()Z{IxM+8o{%TkC>vY`oZ9mu=q0{ZJtLif^v(@b#xMi_5j{mU!}7*23D4jLhJ_Ra{oV|2sMF=j7<@`0(ub<H?t^<99y~zsjqqw9d&F3vP+YI%0vNmPHLNxA@CyCpgrCyY)OgCF^m$ft!s6dUvqQL@siPFC3cCPA>_SiEFstjHY=PHDefh!Z7H=5D%(9=Zh#k!LKC7b@5=IhQXKWvRok6&?~Z`6*Rb6rw|wOoLUZdnHVCV@KrHEa@ywU*Pbe!S5TlQbOOSx64ZlogO;~SR69LLgabLta}y+S6NP)r_C*aXxU!e}!j*(l>Ls4|GL&+y<9jqjqe)U%vZ7hzUBx7cf2)bVTlQYI;{G`JU@I^AmU-z3B0FwnAc!mllH<dA5|KL&1x#HG;cIGZfS5(36K`W;9<RF_S11)asQG1%<ga{CTghxJwkae40;s@f`u%yw@q8b}6Voxi$7?9ZKu*Upj7u42mLpmNh#6?utl@^v%30LW&ZBUagd94!!yRV9S$3evFhzU}<cBHCmaQZ#yVGYfeR32-ibGb8xD8X1qxnCKjUs-pmgZ@Aw3eb~t_Ns#J=6mecku9-KCHBRI?7kOz~*CkWUj&@vDU;ADj7&crdT9hiV!ao{iJKaW~A}$OvaX`6<VFX+j#Vm_Y+?d6)Q}xodUYhsYR$zCkpjj-0wo^Gf6@+W!HYdHYFNoL$On&Ra-8rqGsYcN{xiY6sabr%V`9I`N{hU(atpD3kvdoE6kOY(tGr4kCH@%K#y?Axj2u>Jv3$ClTua|RdrsPVf$#<q!vuPIHV11%DXd0kVly@Lhxm5&X5vNL5QD}IEpUD%xb^KtQrXj`LwIL%VVo0?D{>W{r@*Ptb7pphTc!4wFhH`m+J{@s&(=fG2>)Urdnih<~kOGXQ6k=>Uf&t5uS_sCmcMxhPgOjKPyHu!{nMhw%CP1kh43Y9|{Se&X>e948~ym{DC6~nIl(z(+N_Wu+=73(2&Q_9E%s;9Ur0(OQEiF0pFE4c9?m<dKsJ?#k>tDOuK_n#N<?VqgYcoiUuQS6J<_QOzG7mHt}38grlw>GG{KQ2gVLf(#XAxIv2FQ#8*KnA$bcJ?;8P5d@=ijit)ynF7kNRPaJrbGIuAAk=y7~BR4n6M)FuHx1QAAAnxIbUh~Gc-}mAcI`KJm@JWd7znOeKphK${M2N_St9U`5@+YR9y0Q-?4|IiGR<lg_CUQU@Fn)_m>~Lg;XfQ8%K|XnnYcJBj8IkV|yJIPEHF#zIkzWiJ0r~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_charac(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
