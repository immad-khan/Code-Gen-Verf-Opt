
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import test_duplicate as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qINp`|83{67@AOX(Ni)h`2cRc~y9IWjzdWW7Mr=XD%50d4?f%kX@WLeYKVE^5VqIf_2y-i=A^|XxmYb<d&;8Nj&8vr5OfE)vI49GFmb}^3a<k&o~Kfq574Lf>vyp20w+fyUb#uk?&E~sZbGYbp$4+Y)7ACHFtPpm8v40y$tHO2EnnuZR4_PEfID=r=L0hwV@>#2>WPGnDSIo)vMzl8B^C_CgnrA$9t1BKDREz^`!kOCJvB}V5wZC(f>XN=~;k^2TbMg|tpjFB5edjiU86G|U$p`&)0Wk47TS}Y;ts+pq<LhFnOi;1YjtjBS+h604V(;Ok^+hp`2KNQWi^1To~TVpH?A*v?=;j)k!;JtI<l|nr6I7ii}V1V@d??jz7bxv{>i|4#ls!85*P7DDmC{Tmi433JfIyO$JHAsS$&XIC6M|$OavK2IIAZblyyPwc5Z@D&QHTPwp1<cnNbv27*6q8Y?QeJom`dA5A7g(y!o*L0V++^_NtF>lMkCLZHM&$^MZ;E#p?pPr7kP^y~63w|v%G++vT_MU_4aU>PbGwtlt%az};4YH_U?ZPke=a4nve^_ue^)1Iwml+#l;B3~ZF{aRBZ1CmiX1d@5Xm9dg!^JIBW-r2JB?|*dCV7I*Pd44%WQ}OKGy!D4nkc<>%*m1A=}foEtdJdb*;WQKQy=MH60AP^nHOFPiE(MAcoa*CQ@_$S)Ld2!ojWfMVSHeN1R-Iyn~F#bLm4YT1=9Xl<_V)65U>$ow8otjmAWeja^{$F&N|vD?e?nt5<II7U)3GYJCozo8gH%P^&99LmL~ag&qd%=FaSU#;)GZ=q(%HknNjVc^;$&a>_h-(X{FF530o%O8')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_test_duplicate(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
