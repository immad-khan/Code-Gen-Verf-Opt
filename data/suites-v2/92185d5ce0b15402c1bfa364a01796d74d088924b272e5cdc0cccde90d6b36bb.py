
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_decimal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?PJ#X7E5Vb9TDzW1<2Ku$wh=8DjSe(?jncAU(P^3eEf+)Hd2C`-7mY?eUnUJC+zN5%|An{`Gcs$;F_wK~I|Gi%CQ*_r?f45`GazP}^#xU7!w_9<sEnCY}Ib>hXFTPsSkl2~AS}FtE7a4a?AfUMu4@^>HvzFD`{EWR`wA=fh^^BBDo6Ej0AZp@99aWi@Wf1;M8OTX)s?l&nQ_{z>98sm@-WJK?r(G=?2iI+8;<LowYbPHC;4|QfYo~;zG>`>ARb;Sh2Lh;C8mgK^&~KekFc}BQP#f$rro0Nukj1}t*EhefuKw=+!S!|h8w@B7ZDg<}iEyBdQl7_~y6|2+u|Y}+%UrTrMFPn=GkHBi1Ex4fJj9B?DO%KO=yb$ezTuIj)-tx$NcmuBT?`P&PznKZ_@KC{vnP%QWF8UHaA?XY3trHZgn@McE^WE#njbu34Uu6-$fDD_n>0v&9mQ#LNaDCnLUghi%R&=n4F{A{SGM1L^>~^rc-an(o-4&d^)_`J5e#H~Pdzubj8!FE^9!q;oC6vO!9@NM0;Ua2ckbRM-mBN4yXW<sbkXXZgy@*xff-l=mwo>RH5_6da1C&wm<yii4uw-w<zS=m!k);&3R+RiYo-}`hJwdcw*xib*~jB00-Sk}>e+!`6VdPlz3?Q;@*rjIg!fSxS6KKk*!LxfG{^$Z95uEGUIc(^@aGahSGU{E(nsebv_JS2n5EsqE^R<}pf4!Hi3r~U6pmLem#>k!cEI#kGJi<X^Y#=!wlT5@bTXIAG1Zg9^H4~<Qd)=F?}&JZq2R0W$GlfIzjks0h9Bt*+l?`GK)yH6XP8CLgL-BsjR%FVR&gsg_QYt(ui1B>h)ILYZC?H;zX#J)Pa^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_decimal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
