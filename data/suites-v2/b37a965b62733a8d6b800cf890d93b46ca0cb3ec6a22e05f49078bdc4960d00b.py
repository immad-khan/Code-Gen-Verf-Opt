
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_product as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJJ!lj`6yE#4GkOuD#^a)x^KvAbh}bA7DDemFQVO;<tJk=_U?E~@rG+W1Z46=|*a$YZik*#uAlr$E7=IG)y<y(Wo0+$}@tSwLxASJ+eD8ZdGaqh7QM6F`P#XPQt&c=n0dWmP6+{ih0}${velZb67xj4fmf)zvAWncd4`Ky|MjIPt8rp=vw}IFTq6K0W#2ygGK`ekc4VtShYY{Z+@8;%aygCx;9}vIc^*V@OAnsJG@eMGl459;?_yqr@qmi3vZ88n7yCYYrOPXc9v7|<?IAl*)X__l_^edW&L%7lu2n6~KJR!1+qtEFtc)CA&iq9@jI!ZX}KC*uUrk;VP2n38v_S-7~<VhREP8fh5XwXi`cgpUzXX5}wp9bvHN@`CFdI%|PqvhuLA_HxLQZj3Hy@e+TOj=HvfV0i$IpUvS0!$hI06KtLdd!}v#ZXRW>4~6DdKzl{5FdPU-l(@FJ8ERiENxdZD_Mf4+b`XKA(tpT8UzZ1qE0*L33kVi@0LQm>d~wrrL_Z9ha$$u9rB97n*xTDt0C<qmsiFs(~^z%rbHSma?J-;!aTHH4gjUZ4OJfV4XsO%nDj9j-dMm{7yxQxZ=SjV(;bhftzvUn>e0K)Hv%y$A>^Wrse~moTm*7Ly3UAa+1-fT7~oi0u7CCEb10=4lI5G1ob^bM&p8E-PrL$bUGym1+6t_QXy0R#!@e1fvPHpN9%Td8N?|oYHkx3{&eW!Mob&+B-YjLebUw_4if`=@{)>)28(wgLft_J1pmH-nWLg3IkM{$P8)q{Kz^d++qGKnCOP(+LB*aq62(Vpau56S-TNxkR#-a8(z6}TF0(s{4+pkR_SE;m_KL-l#ZjOQkK$Bo9(36!typbZ01d6C9MiJwSWuJ)n8mO42(<@dnn}TJiX)IH?Tq(Pu9qKbpi|Jz^GTu}pM)rCZQ3EbAm4|04wMa2E3e;x5F{%-cm;@Z>GQaK^H;xocb}&gP$cpEV*5oET3Ekjw%JUt$LG1~F;Q1n6DY*nOzRS%oEi#3U6P6p$ZFBSld`X|%>f{rpBs8#i#QU8|#jNC8*K5lugB?Etj<LdBs0|H1KQFfub)D+I)rN#S%XnCFF69ji$G(6g@9s^BH-)`mi^olF(Ht|rLqbgB9fEUK5M$jx3X+l<P_zN`d-*nL1`b~78GF1_^#^2fIk37}m^EV!0w=qEZ82@DgwMi+S_P*%$45$$mFLoj0kT}zRh)xf^fc1ZUsVUp&LvW@bINcaBq#M=#>v?V3^bZ$@4B`_1yr9XJx8u)+1T`s&Y>D1cHn$}tVohD49GpTnC?8p`60!|muhw%bdmQ9Wj&vD?C5H4zA~@B_{~?9lgoJVV{K_7;3DVL-J_M5i%cJ~%&nm2$O!e{x00)#9jRIEW|ISVOF$351|ZBnF%dWTz0}yj(F@0gDS-}Kg)T*O{gCEZ@USu@=n?XvLbmeS?Vku>HPpcRea&5@0IW4{Pt+`CXHv@qCzE!yMGPiPfGP`$>45n-bVpbv!AhHRvO_T^xLyg|6}vb5zaBZCO%gjYuf#L&SnyS9qt*jG^1y4O3S3hNm(tmtNSDtsMa$qs{{RO5I7t')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_product(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
