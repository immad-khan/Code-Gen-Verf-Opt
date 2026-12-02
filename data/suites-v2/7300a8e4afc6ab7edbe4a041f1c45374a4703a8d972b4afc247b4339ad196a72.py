
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import min_k as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02ze~1)S9N(SU-CGS#^G9Mor60)l3nBlAAhs*<k28gkKq|zQcH8s3t)8c;L?MM)gdwpBA{_l9mWr?vrLw;YDuOtUqwIoy5XICXVuW$2HJ`UTGjHB|GjHDP+pGKIbMtOyzQ2FHcQdsmlgX6qDa-wJe-78yOyAl{V@tI<>dbZ5Eo-JQFubi^8Fg~)Wqx3|vaRk|?S~8NhKB1yTb-i2By&IoH%K1<FRbQ?ucyR!I2U=;8V|X&^C8-HXSJ^S$WX%pRk8>)@OQERFb}X;LccItX^d2MIsNTrZeXNJNWZ7ZuBxjES<=2|uV1suneSdZSr7n_%XyNmz#ha7*@G@ip3L5=V-LDy>~S^VT9$YQj5FSq|L1I*M{e-pdc%RzWSKAA4g7<p&V%G8+%5^kEdCkQ3o?yMIvNMUu9P`HHC<6uYQKNnAJKkcEz8NYv_sN(i=^7##nQJKABtuVOBawBR2nReh@#;NhO`%MGAl-{dnJ}nVwos2ZA>2E&IKVnq$w>|z7=cNvgc@02cV3S5ni-tRT+gIRXHb-d@T*<)I3X&?SRJsy8(~0qU6nqB3h1e-vf9Guoti|r6E#BsdEnTLF@DLfc>+bCeGgwfJVVVN%rff$(WGs`IMwobaiT6&5!lBBmovYm~bH}?=+l_0Nw)}1st1|a0*c*O)vAwhkz3r1)=O4=~Gn}rVK-gsFdI5EWf^#PSJ7~yg|kR6M#v;*MO6NsUB4!wgd)I^F824z|VkRc$dYrm-9k<(Fkc(zECkw0Zs$X2+7yoz;ae_x*dAdTbLL^5>5)|Gkl}&nioU8n2no5w8EECp6Ajd7Xub%#X@5|We{0p3D_+KTn4xTa8+`>R3S$T*EJw|T~=%%o|VTW)uhW=K2#c;asyB&uE_Fl+3bUHRdpq=l8G@;sH#Eg-U>V32Dn}DkRWu}XGwITJnjVfRe;qRQJ^3nY+46F`EHfnbbKF~o%blYnCN){zYW>AStceK1M6&pbvCD^Q}*f9K&Q^qL2g8ka-6YeYm3+lb5^BAbitqY!*>*#?*QzSlu*-p#zeytMrvpf8qYwdXNAyU6R&-lC_wgu+5scwiyw;Q?=aI*6TA-s4gn4eQs|blM3el>;Pootb-){n=rA-Nin~<Wbl-#sZv)-|ybE~WM9WvTV`_@yVD|ywBf!Ueq#CIJVy!8dOS<SvAQqm!-Z+;bS&H&C-III=8;=7f0F!`k0N+X+ZhA9mbM=YaQT_lqev(uwMK_M=ztesN{7tD}PF^ZBTfR!k(@^pZFHCf%q*+9qdz)yjs@Ybk0qnm_EG(^F<abk$D&I|_>9vpr&}$Lk62MZ6Gmh^Yaqy3vffONM#O(@mUu*g)%F@bk?Tf98%lx!lZgFyz{+nHTvXRlKW0Z*%Dh$&-Dh$#|tGm&cCi@zs!dhjr>ujqdlUy;zhkX*O9Fx@>pul~A2LKx_Eu)G3IofCe&&}ZUAfN`QTZ*2=XF<Npd1cJc%dLXCG3`+`cPiUsaHy~ydhZ16<|~7tIVpTIX~n8}E+9`rxIKWU0eb=a0MAJxr0Y2^IzC?j&jWxL0Wa~XCfS+9pNo{l-5Yaib_h%k3rrFZiRwco%H|cYd5w>I=KXFD=QvVP^GvQ|0NXQF?9tm1R^T}a5>?)=Y<AVTHs5lOvcl4@3FOL3zAH#_AQ>?FM3TWh-uT4Up0+~t!<`9)*=K++0AB*W0*nJDS;6Q2AKfWrP+;|wlBQw04DnSd*v<b6`{C0m@;l(vY!`8Lqow};1H%0Y_zN%tI0v`@$k<Wan_5h`=WIoB)R_i@jcd_X)E3iUPXw#}kU^WGlyoAaXGoX2Ytj#x4_F9TESND-cVJ9<B}>6(Z7*!4N{W3I&4jcwOp8x!afXQ*Y-nOEhefUj+z7bYjvp2zEiTo;?=3tZ-EBizu&tSo>O_I3sK9qX;C}&wko^e')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_min_k(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
