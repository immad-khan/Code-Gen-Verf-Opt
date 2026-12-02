
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_pairs_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~diy^a$x5H`Cc=SzUw<WgLbA`%r11r;I%snXq5D+J;JP7yTh>+lA=05u&Q4{!|~+5(9R2_X*Fo2)&ao!R(LL?_>_Vt?cL`)2Iiyb(e?%5Spf-|M^0P~T~WDzk=K4cDUmTx_=8^pXBvJ=G^__}hG{_H}I5NV6u_Yi^sFwSGO!{PEnLsW7XF8m4N^pJq*erh2V~0TDufHPs+zTBBUUDSg|`R#FXW$F+K@Pu1((ATBnRuy##f*gadA>`Sa>eTl7{>KsV~W=61Hhy$>Lra1z8MtW=#hDd|OXq_QgVYI#<Ys?w4=yKz&KkxOzfT=XRezqBXdjIz2h6y;MjEpc8NI!|<{Dc&1^bC#e!ry2JF%FDyY%;JJY0j8z0}cX_ED0|l9Mbjx;`F#9c^^s}r`&GKviU3FcAun9yqwj;$Om&Cr(w~oTbq`q^pv643yl=8N1IBd7^ady^Ne{LJ+QGI>LL|-`t=}Swc!M?*cqn*8DP>ic;;SSmbRD6L)bQfJ0(5isvMG?*~(?S^`?4~zZ5zjqjP<PcDwZVwSzh6Xbns~x`wm~*`?mG9E_<Epxa)sH6kN$NNxw_i11}S(NpLaG_dy5$z*agzNri7zCD|I<LmixY(CT$X%N?f3SQBvG}Hom$r+P!T;m>rX<hrauqz&r3RE!7Pe6hQijZQOa9tFAi;qJD(j*-XOLs2DnLgp%%fLm#;tLK>1unk(>bvE-M%`7{7iw4_FCp@7q5fAf2Q08kU3vlbGNB{lj?D-b7+CtZ2kYYop0IunB`bgkDlF3@%t`Tq0fhXE`>PdlGKFo(&^g=C5plmT?#PPh<<dug`g9b7n3IUMLm$2>zka@A9f}e*?9$M!S02XBIRUbJVvY_YZMMsJ|F*XK`RmKO-!EV?&?THAq;^YJob4vIet<*B!?$Z^fLjsC5^|t_X+jp*j>a_VYJ2xlUB;{LcOROk-S_Tpet^~XYZ9<pq4i0_RucJ(=ltAJ3dQ*#p$q?_;vfLD(?<>&2`*l|3N}%zna;_0)tH)14f<!Gn4>O#m*SGN=k^qOd&6CnW2eIuSe2QoPlV;DU_-%+FECXk`VncM8*+dR`N?ad*SJ;_+|dXdY~SeP>*=RyPR}5x<5`K~KKfEJ;@++;1xytPya}WkDCRh_)>G)}=Wx>G=%ZcnP4D&}g6VuP')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_pairs_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
