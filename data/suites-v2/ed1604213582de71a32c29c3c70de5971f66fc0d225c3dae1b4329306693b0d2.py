
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import first_odd as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJTb9}|45b8O5*|Gak4z|CKsVAg%sJgczw+6w&I-JX!OV$NJ!5Bn1O!>WlCC8=?|&DI#joo9+vDR;^$;<Ai_dTChZvR*@q1KQrN`+>T#f$?mC$-F-Xzh0R{OsK7#?b{5RzC4TWhHm)6W>jXH*r<?2~B5y`RrOH9d*jB$8JAp2RVUQxcaXx+MA}ekAcT**J0=pU48)F19o@PcR3-LA<MJAOffw(Wq%OD!ThYgrqSr4tI*tfM>aAFPCIM$ax9hxcWU=r0nG8pOPS0!8|(=4GO$TpSB};hL<Exut{RtkeD{Sf_G278~l3|hFI3kgfucWE-{!5kGJhS2$PA{A}J{q=pyaZ)MC-j4P93lKMn1k;vo9ytQK!C)D7j%m2&3_;CrAAVN9TL(GEp3epAZQ(h9JV5LbU*{$(m#8WMJ#FeI;lL&k-*AkRDVtRPyJK$3b!yiQ?X0r56UK076;vfP=Jy}(adB0>pJ$qBPn8GE94rN?_~CCMykwQk7dp#eDn4^8gZqYCB3OtcbmLmp4G%pjJtmd4U$#CuH*dgq5VE$skklmZ;CpJv67e&Wi!0_AsYR(ZWzv!#hfH%iYGdWRl+BT7fLnCSG_W(0UL$7X%&6&Gb=H77-57GQ<Apc}JIPIRYL7QD)VR|AxSvy$7|u;pI`=h|W$w{b<ul*g(R-1olf&`~&q7eS33Vm^qw%sp=eph6MM@c}}Cy+D#{M?JoOEsy5l$T%-gQqh!jA)!#Jf)a)JBBP)b?1~boVAjDKWpU$B=7OHaFQe1;Q(zd5o5Z1jd7Dm&)=>yM{Z=MV#1^cU6M{s6k^AP_V8{6^=%q~tT1;8jFapa?Np8)W)yI%>EeNB<_(PR3fCdWGdza-`Dy-qg=<2h`m=?7W-J2FOZlQbOn9@4pd75xWFT~)_XV}|_Lxpe$L+t3DM0&ONe#S(A;OAc&wd;myXisb?Egdh0xfPjAnk*ZKIS#Suh9)9nMscwDH?9C1drB`%*Zg{>HET1@#@&Ry5c1x*_(eii3bx7Q@LF`QG_K@kx6|HwUdW2fS9kv9LRP&4wO0N<W(h02c`M^Z9agFj38J}T')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_first_odd(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
