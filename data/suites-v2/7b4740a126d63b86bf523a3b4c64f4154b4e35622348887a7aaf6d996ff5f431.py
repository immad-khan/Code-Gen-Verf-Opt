
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sample_nam as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qK>uwrH6vk$EVKH`^r0G?vw31_~mHewOfLo^_)RC*yZIxQ8HNZNMY!)(5E6k%hPq1&%x$QE;nae_dge=3JnREHhH|HFG!i`4b`{t)T`rma#KS;PhS+*kK`6@#>Y2kF3jz)-npQ0R*XfQ*0o|5ogI$chR&#1&Nns{?QnUf|?7bN;^wVcdy5}@H|Oo9QrL!^liDmtoAz=XsriolS)Iz&aJzDoZ!iUv3_JRANzeny(N&-<kPV({z5%lwk6@BuGKaP`NZf05?L6~S#)j(wEJ;Rx&)3}%y@gk$c3cJfNPAmT1a?)Ogb_ik`t5ev?HcPR;8BK(?!7t?%9efKvSO%f9Hvh-u|2*|acW$Ao^@+Aqfgt`7?IGj=!U-jOkn4a3prqnCpt4Wg2im#ykPqXPLCCz_kLlT@IoRRPcl#f>=I{x=f%3^i77$IDQFjl?yD-!(FV}i#BBdYcE9ew}z<UI?+MY2G}Lscr|=ke{<yEA(eRSVrULPprKX=$|ww+%l4a>AwS5O5ck{uF*HVpXaI;>XQ^QN&&PCO%}4I&yCyz3JFNH#pvI2eN;2Lt^?me<>F#J>Jcx!|F}lmjWl;UH5x^5-zW9mm?)v)=yFY_1WdyGd*1dN~_asiJ>?ovP4oOhaoL=eYwRH_;)>qEP=Nc#mcc6aPk@NLz{hAEt3Nt53@OD&k}k*3qlYx4{8(v##g@A17k=uAuR???or(hJXbZOb!^b>NPG@fwz!*MjK6~c*~E@utS;Y4Y^U0+!SDcRcR&vlEM8wn?I^d#X6o7?EiMMLO~S{Vs9X_4o@%&{C^B(9;6DM-P_SBEt8d5ig@kNzph~oXW4lsgwubx^iob<W_FiRrx<b}8=^)TjTa&hz0~9|gbf7Hb6JVM%?c|z)0k<hooadCL7}8vUo|#3e6$4lDSmA^}+i!>#y&)`DgbW}3oH=Ok1jxBnt$u;2Qm=9<6G>K3T8g(7QnDp$oRmw76<t8d+J(bGmbi)}EdYL8*@Epxm3TCSsv~Sl*l9kTl`I1fmzAP7bj6o|pd>$P^&G!c^$d;`r@Axu0bOQGcYJMBmc8Uiu9wTU)aHPKwe%6)rIKJum}+bN7IpByv~*4XPj**<-3xu24oV4Q$u0p8u7rWTmFUP;#vUW(`Y@MEk{Eq8lcPWoJ1B_=tAo~7=~r>+KG;L?{A1yHPKIs-ltIuK!BlhweU|)RJCeVmD@X!G7v_eUyY$R-P?#YHYWooKSgQt|%Z<txo&yMMvU<!|opq+RLgFD%p;jv{elNbT<*wSRL<k7#xob%R>#_3iZ=mX2t`7d?Po5fi*9x9Q+_|TsA%%e5EUQ3IrRRbg7GF^;Y3aHqIc${lA-nQU4Ght4?9x@rUkWYSvAR`R5pBIEzJ=Jg-NhaDRdy=YI#W2QM#ECkA0%LNzPFC$vf6f7Z#^Y*L_KLu8^JhrCV2e2b1t!6rifnaQe|%zxzs%<Fth_sn~OtB<pXL0S$@MrYvpA`oI^A`x6o1jc1oFvL05TLo!@KK@7F-Q&iu;O7CVO>#zYWD@|mWWrz!^qZU_43fTb$djXa%^>sH>aDv=i@{t=K@Ez?*)Jmy(1oM`3u7mK&t6!ufXYy&66VxYn6S3a;-Ivp(ul(yDALsnA2Rz+_@wn@K(a=!Q+9RL4X3ExyCyr?-AF+g(LI>T0S8_8RGW^>44oi^6a3~h*^-JfveY9cn+vTtY((52kGCXjJwszO`NjSJXIS;iW%SkCDBMjhNb@13iEBuao^xRFOML={_W1O-{!QZ_2KuN}^ZEdK%d>|IF')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sample_nam(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
