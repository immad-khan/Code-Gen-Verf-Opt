
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_val as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0=~!EVz)5RDx>O&d^vRw99<m1s-J1%<+)93u79Gf3QW0;y^%p;lTdq@-v5iEl~2z~T>j!n0;){k&tRshuK04^yu_JM(sCc6MfSeNn5`2K8$%{x@#KWZL*Jxjel%kLvLt@`(gQLi)Dy{aAfFyEs=gIx^FO^t3iHZxHFmM6IS7LH;IvZW7}wBKsi!VR~ANzSGmp+y8X3_2bvapPQ?PV_(1dJoCPc39H5wk&0*~CRa1>U>Y8uot$3Iy!X@K{OtUA$jaA<P0M{iQ@d$(%@j)3rf~gF<Izb?|7{*BQa=sezJBvge_%-(78yiyBtt^20v?iBwa!CrI0B$o7m@X}NG%{oZX(im7y^*52{Mo})g#h3gc*F}yx5Kt%^p1?@|;LdTYh?_9@9uqenNx{Ivk?Un=V!e7z;B2wQi6lLxwl@j4iAeI>vVq#fus^3)qks7qHb9c8&&=2=B9Vd`EbjrM2LRxk49$mQ@M|1Yctbi?luzV$m)aR@wv{V;>+SurlvLR2PcsO0A`Bh~TwBCBofUv^E0!h4`&r5Hl8|=IZdUljic|1?nk!L#r2zX`9GSOm6(iB=c%0GO7djU1rAzY>uJ?6BsLHxdskb3UwX9>=JpYKT|4FdqlFSsKit-YE+}IBge7Z41L>yF63ZL#OTvfaaT9wesiyV1*fQ8eo+);qtau89>8!o?>o9H6qF+o_Fw6Z-vv>EhHiBly0V7SnX!^6%ysWw_MqU|+%zU;r)6*o$QtZ~>UOfQr$c7V>??l4>@)%*97(PUk7c?UyUkB`TiasH_oYZUFGIH5vZ?}Y<~>7j&kR_TTTpq-0OA@3mzZ^nq9bSVQVrX7(D;=Y2DGoBx{51Tp;{NLjf-3ZFx4KUl>hW;I{TB~DF<PGZ?XDEh@qawP*S}b8@&PoTc%W(;V|NDB=Qr6V~;&mR502ThAT2G%WPZ~H36Ag9D+e;tjf1;ZSy3oWEY<DLN_N{@K*juv-bUJ6Rr^SEz%Yn|5Oa9|HmfFs&U0m!PaLyylE!sFz#ph-Ehtv^%aIvGhyq$I)mgLT6C+E0N=TrEpo042wv2w{q?Rmw|jHiHKCmr3eSL5_K`q=WZUVvH4ar03ti<(x45{~^#)JQdv~j6+I_c%_89htGkL^DX~PgpE!^6vL%(FHTVa*!mb$Afa-lmw+YI?;n0qrcFZM71eT<xb7Ayyi35;9b|09QR4lE%vR&hs`*Ux792^-b!Udz-gtQ!T|Dy|D_6-qhmz$yw$x6!bfBt$ShSaGho12lIjoBPGGcW*5lypn|G5y$J1aG79l$BNp;0El}I<gH8kwWD9wsQ|C(YN)bj<R{^}hrwh?&d)LH##hNv(t@F!h2ZGY0_LAzf_i&JSfW5o<?PZ@*jIUn?TF2!jq@9r52!-')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_val(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
