
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import cube_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FbYit!o6kghU@7}(sppimjp+Qg*l$0PsBylkcApsOco`Fa(tSc4e8U$ldu@yDp;SWHfRDNhMKBCc(XsV<)Dn`UA_yd6kAtnT`LW9OffkNGx&79e@^Vmn1{+RBaIWv3aJic@0%yu;!hB2nRYk>Q2ai!ao$Wy6|H07kpkS0r-9BE9_<VjOOno2gUKxPzZUp;9o(yS-VQMYmCyQ?~eOXD0P&2R3~)7V?dYYJ6_^g7Zsus%xVSi{|Bo#UgYyj7E?mi=^!E_2Sf8XuLx8t9??_ql&1gE3sX;{GhqE%v%kl%!BcnxTxu=^-T5^d;^Std?g4wn6_g7G1~g{GR*`E*9uoL|lbD?{6#yCtBkyy1M=Q=%)M!e=jT+1`>i=CN+EKs=+Nqb7K+7t8~fb#rc;se-g&2yjsZ5I(H+^;lF&GlE$&_s`Z|lGxW9J&i-Lh_VL8Kd1`F$;Ek&j?B?h7hmP;~ytRnl48pO`zCY6(c<pQp*s#B8vbOCyG}p2pIkLz2ur^n;H!XhYz`^1qi_c;`-eOE(_NKMX=a#%$ITcv5x7*G2Bib6L+S@L_c<XCD6N>hM$v3_{XLqN?XR#jOFa!2LOw%WH7*I*R9M1$z`6eNH{-(erJRq5A3i=DEE-xBlU=EQF(wgVAavLmTHsu*sS<tZLR+d%lkNymd@=em88cPk`sm}L8w=C{mwF^&Gs$FO`U9Zw~QP4EmqjQl7O)5xAax)@PNi&1==+kIMtI-I$j-jWwhqkphj?G$$^fYA2!ZlC7GTsvP#KTg95dqlj%=qIsY?<eFVT6Nas0>44&R#R<mV?KxUr<!w9mfQ&bdCvfeRF!L$>q>=t=&}^>7gwUd#k1dyFiS2KKJR#uP+?-v++RR&gCc1&h;@5JWtzyXkqt?5!z5eSAA~%!1ggG{A}D;`_Xvobfb@X;Cb1QQ@6i4WkaNxk!M~SFgwPgHl9-74Hz2ZA~c?wqP@_N6*L;4^BE0|U>eIw>d!zKTqTxc10_b{Ja_~|X8J@&z4dT-rcZc{I<|&~7a1l#K1$c{M#Wq(2QyVN=OjvT$G7)+otx)%mwG$WwfF8%mfv6T#*ldS4j?J94yqt-B4&t*1eWrf2-POH6Ay1A*a=^<efolirC$sP;cnHoFZVZooa5ZlZr?I}`)Z#3=etoMoNYOE@7|d|P2`->Zj_f(3-L1amOj0=F_HN=4ilxs+nBUC!;z&(-loqyyxo`#!j$O;-fJMAsz-hl%%^C81Q$a2C<lSX5U#PWXOOS^zz_yh=%@5>9>kR%F2;1=))N@#Hp~VhBQ7QA7ur$+2})8`3^N!?Hi)CX6LX6iC7u63O8i8HW$4^=83_`}kfOUJbM?|!GMXfPjd^aVlUOJ>^*X-<33#N2>MT{|@J^Rc3*K1@E8=_==n&`B#2}*Q)G&{)hm&h+LeZ0Jn5R0kb7ck2?4q737`?su(e~}5U%z~3w9JiCd9%r)_J&dWR`$&u8ZmvNROpQ0L)v=i160NN2UsBAC~thDuv^}U87p<55Qv8?75Pg<yvJvdv>X7RLDIJSd~)yo<)Nd~TbGOtoNg2P>azK}7VMg_M|avy8Z9_~nhY#j*buqng;j1&!{Dg_k@#Y84?H0YQlSt&*$-pBqdnd$5C|XdJw|9;k8;MZL>8XXDI4o2_2ag@&dh_nmsrt02<?)SR3306P{M@Mn6{3Y6Q_GNfva1AH9Qh|tuUb;#3DyOYRl@{MyS_Tr02Et`X#>C!m&tt$j*UUYmrq*PTJK9uf@58sc=}34?sU0b6{a@5<&Qrc`rx{&|iA;QE7==ee~*jjbUi3>oqz_L0SUP7E@fXx=dUwZQ)>-P-YZAA!1Iv^!%Qt*6HadzR=^n5Tfcmi{@-^U2!4(R2X{FIj3bME5r-9M4dYP^yO|U{N&In-VS)(ICKXFBsd<5YtaM~hG|KpgKK@Bba=rJXCWR5m5x~TgL+6HV^-EfRLQa;PgaFeUmw>hCYEVcqF<b+B=g9v?@X!w>a9V(A+}B+Pf6x~Bj4+s-0{SNz9F^_$_D$JZS7coX85eKS(3QV5xoj+Ct2Fn(YE=*A4kloQSvWPDNm9k=%1&{arF-v9ZPbez;I0hwho9KOJJg$V%44_-%P+zzfM0u2}4)sOd#HDr+Ow(-+f2R;Ud?6cp)fS4i~u)BvyoI{UlH&Bz<vffhyGZfizt^4D~rqtKXxKRXn=r1D2!;OW%DSg()wmKacN|jq~DtGU<zty?ftn+x_I)s;iE@-9L6Loi*j|{$j5#<JWz-pvn3peY21S<;t!YvP`Ag+XZ}oD1>FcqeTyoG<wS~c5uJc6s_?6p%9JveplXhX2$6zHz5G0j8MJeI1L`8JZXwfqdIX?XE+MC3-qUv3(8BMXEmTveV*mHpcrRO?Hl-Am#JM`y!DcN3lvN~W#0lR@=Yb;WZ6$IMOGpXKUfN1N+ztGD!%YbRy$SSUYk)l)G%g7Wh??eT;R(4CKy%SWAKX(d?(-=z}Ep-U#BadS$D^3DW-q+>ouchpNR8C=7j1Ox;C}9%7D9caO<SU_Qm`nQ&vq5ghfd;SrrijbxX-tiM(#9`i?Gex7ma4Ht9fD;BM2n;)iiMFztU0*DXT')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_cube_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
