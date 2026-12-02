
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_tuples as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o^OK;>v5Oy-QC$PJ~E?Hg)c_6}O*c~=#NwQ*jY!F%`5OCme*#id-9Dqx6;{*~&NO0lC1#Spgz=1!2Kpa2<BtQZQ@(cVgn6GO5828I=yFCM!8pn25Rex1oT~+NIzZnF<XmGqd`MExrkYtd?lb`eskdyQ<9pd_i2@wOjAtKy319CRIdwmI4U~{d)j$XbKWP{m-xW*gllpP6N!FWg#Cv$cus_dpO(|hSH#9u%Uu?liC^S>1jPvgc)c9+?mEwhVwG=2nWbT9LV^b}*#RemE^EL~&%Te#i>xyo-qGiF5Zp3bxtn6<bY<eswVAXh6W--Z^WC_M$vcY&M(c?jf)9#sWlfVc@dMComKZ5!kQ$RWrRJZhK^fB^)t9)q07k-5LBM-qt#@!&iNI0}pq4=~3aT;B%*6~!*dh#%b!#+Yq-3FJwTm-rDOdn4WjkYXJKlO;*4$0ZpL0*Z|s<(6J&74>+iCN1`up>ASqIEWSxgIrO7lDi9YBv*KZ*{)^MNsf37kDlR2Dq$CyVd1^RbrYj@bN?V^9tF9oKt`bqiB&5j9ycp9QYs^kGUKY8)#M2}<Cs;@*^OSGRRMo+u$Z|WX)Ps#vr`+KSPLl;wIvz6!jjiOo~kNq@NqMY4nA&>MbBj@M}rEK(->JS;!!C^k|vXoxS3<V&2Lnu0ja#?pPs8%ol(!(E$YO2IeS67s6;ZK1$hqS`JlQE2GT?ZK|hfoUNFE6qZmt){{qO1AlRM6%l?tulaLF2$XN^(w82v2KOvh_iZo3_&&VEn*5|IlhNJ-now$VcND27=$4nv5usKrY9pYRz$yz%^;<iH+$>}SS#oAlsa@8U(%X+LvDXy3$y^^Eto+Vln9fImroymIH)HfwO238fiNlEpKB=HhSq8#zp6o~h?vB=?Ks71m{OjV0g#Clu89qaRB>IZl%I$sBQLt)4M>bxTfuNErAS`{4h@VrMavsulXjur$%ak%Dg40%y4cgd_~aTivwYhK~K<<E}GvIg`9UF}Fy?lvgR3YR?0s!e3^Dh~l%yC5|S&bYd@zP8#xMNbLP6x-f%4g*6)Ix=lhX`3`LwNV9HzhWQc0OT+u_71FS=(GdNh-*8rZ};n=r&@TZFB@;@8ER9(EuD7#?img{fLrs?(z$VKPIlXkGpG>jRTx`TEYh`iK;8}HkhuuWT$8VA`n*nxd+K=(bCll$d0&BY@1cFHWY{3;PqUBNv?5Egy2(irV?spBi=zAo-B{mK7&ufqXj1KG6v33PI`3zg`eVhJ&W9i$DeUZK(d7cH)(K|sjh9eT0e^7JoVh(M*}Gf{(zpvM*y=8jkAweS#F68=pM#8xlAIPBpO*+?@=-asSiUppeA}kve9kL%OQ%9_)o7~e85*oQRMs|w%&J`F*lH)v{n7)y>vUXO?Mm}()&ptPb<ouHab=R}{>)4lv^M?BIuG$_RpR2zV<?$ok<O5`N5k{1p@R(JI?-~!B*XiGl6&tVaZL$ooKSwQK&jh+Zb+9)+0z$+bF^!H5|lPM-?yL2CH0Q3O<#e23Gx-l*OFF?l{9HnOSv)A{)n*<;n=?F_OR7h7!>EM-vrh8BxiFqPgXklcEx6g@*&)Ly)nA^JY=!FS<7`>hhl#vz?KfcK8sA3%|<TqTeRWrmUr2$Kao_NTf4y=Rb)SGvR8&Yi}pb!(V5i8Vh&Z$O)F(Z4U)n_l`lf-on+U*=dz@MEnL_?B60pwgf^jXn;5Ib7cFIDt~n@64btyGzLyN>xbWnB%x=J84%`n4;98u}<zIpMI-#>2!W;i#VVs-YRwjC?AiEE{$r88v9oo9&i$8+=6v#a%AIG$z3M&)1?y@w8yNTiC)IBVWT7(7s&mLDrKZE=N@~dQzn%=RL*}LP<gu1O4BUQa<EgF9V`5okss#O=Nt98)W@!WFh7Dx8vbF}>b1o<nd?&Q6Lwkm-ZT0rx+S_z(G8vQrOKOo1@?O%Rr>W=')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_tuples(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
