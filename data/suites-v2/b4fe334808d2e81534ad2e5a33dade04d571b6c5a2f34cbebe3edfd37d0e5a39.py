
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import multiply_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SCOK4nG7`~Z%=gy=_nwr|;qYOe2ojgPlODMvOE`~0Yi8PC%E`{+bR=jQmp%f{$*##HUN|1trb{AZzaW$x*RFOeJkhmyPNG=AU8ejE!{{O${dCxhylPvx@IddNW<2&E^|1%q>f*@#y8zb;h&EO-ef~bM0gV+aOMQI4_X%Gt_7MbYCi52LJn4obnv?7{_%iRp30b)j<I1YUiAohb81u=;evsGxn58^b4bLzyAbc%gkmK|{lDx_mD5>!aXxiaYl?u1`q8>gnQT{@|*8EppmceRx_2E5VdjkQ)Y?D4+5afvt1wB%ALcp!TU#1>N`J8&1cIe~U^>D7@SIrI7j)eZl#zwBQS|A6=##9vIXl`MM8iDWhSGzIUbbKGh+5qgswY>{LK#5NOrVtRxNxzz5~Usc=?Io+@(dklY|vZ_C@mz<*egN$xi;uv{Ds7}1oHZhrF<C2|`;>4zK<g9S`JWUi4NPYrG{-8LL<8FpqMmx$dR4EMi{=p`mKge3!W-Qo{hTGah9%~~RsnO}r9z3`Hp)FEjkG{On${X)m0u&knYF1=y6k8?6Y}!@{Xduc2s9}vP8hp4ou?#9jkASBQl|}1o8FV;7hkeZYuISLM%ciub*r3E5tfNR7E>CYLU=!lOML%S>20?-6j4d!E^MM4ik2GQ@*0E2eN(p#`gQ7Hs$-qpQJ<fY|;8b@9s?IGg#15>`?P}&Q=!!ro3R{ShP1QM40%9n%6&uaC4E{``2C7jyDw-7u2onn;3K&CTp&Sdb_#Qfvml*G$uo5$Havn&EA#|9;Y=E^PP!mZ7QQ*JQp;pW_0}Xhw2|Qde<Tl95Kf_(L>#I&d_a0&FW2(5$ak|L+$}AgcYde;OG%7v7*H-XVJO`rZj*qYWdU5HV_U6|M^Dn>f&55=I<MIBHCqL>u)@Jw;Cqp#Wf4<&-<oVxQy-&Ve9lU+zwRVpdxWC<_dH1!YUCx8pA5xQ=c}CZ`O6P}DDI_>Z%B-Mcb+)wM(*!^hJ=%$`WXM=4;wSlPq<D;sq(Ou?zn_)NK?K#!7k-*J)#=AmZ*E)oqL@ypG(q#emks3{Bl_kv=WuGQa#N(qd*L_6%+(=iO`+)6T&m2z1G$|y$;=xosxy{@Jk}(Z(HR)^<QfPq{yC=5Rq{|b6}O^*fa|2DUfqHh_|-ksy*nE??_G`YYm)IZ+{H%wF|qfjf<YbJUo-DS{8yx|WKAruNO^H${+gc9HS_cDc;HW=ZqYqur13M_V$4%AmtO!ge*=9cT}$YRCeO<)*`~RK@UA`GCC6U(q`Ni07Cf<ZsiFrzQV3EYg`M$+2#}G7>Uj~dWT=EdqlCJ(keSdSF+oP@B@L>YZ1K9rU050Xo)fn4kk0hA%@<F<@pSOq2SZ+w)K~*br3Kz8cSX{?6_vEk9)0ELO}}IXiekG|E*|^*(b*sE97*%OYf1K^;a~8^hJ_<X%Vrvc-+GC3Lx)fK4H~64IHYcn*N|{vslKmJY2SW$(oTZL-b(R72U=`qB<KDTh?qNe)<L+f`GO)CRpHS{;n9^XlRa%2)G&#Y7_4Sc!{l<kXTCl8#Ix_+);1k8CLCj9t(+K<#&3A2E3zSl#n@3)*5$Ul(g*Hcjy^n~)zf+(X!YD)XGwcKEpb$+rw<n(<W8pg?qq6UNv2lhOQQKzzmV!hLhWuKcs=<OJlG9<DZ>~y(2+9i@C((FGK3}`Di$ad-chX&i2NOO&G&9d*@yehs7m1SJ{(!WGZqAvx5U^xaanAuOw5*`r9IIo_cVFDskm;DFQV*Yxu+?pk#Sk;k@Y+U*`YhdO;JdUT)x-3MHVo%y%jLUmyevdW8Es{f*@=nRXA!r<xzuhuRLnVmknk393QSdP9sefAE#@@qwFhY3O9hK)>Eq*ns-nVzffRbr?a%wSz@xo`LQeP?fQh`WIrEN%TR%E82!?d-}WbO*Xm+V4keuC8iPq(F_{uBqOaCl<`{)Qlv`Q^Vz0OK1IHd(-TzjjEgO5frLDdvR<iqklM5qhvHso=Q52j%HRx<XTI5_KiDIz;n5vPyD`jgWlXpwS8q1^*8Csq&>|@rVzGp$)J)NI5J!Mpto)HSDZ$7|j^0x=GJ}<n)kMp+i67R&Q?cVBJ5NVQ_WN+hLp=!J<SRNPhdTch>Eup$x!$HaM9bZEAKeLaT0{')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_multiply_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
