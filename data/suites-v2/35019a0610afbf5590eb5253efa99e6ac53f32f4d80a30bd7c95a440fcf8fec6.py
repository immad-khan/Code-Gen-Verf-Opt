
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import power as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Xk$iTp$$$Xm$NWEkR5iB4g5J<Segh50Rn8krC%nB0b1QMC1JP6?;up$5c|No!P00tZE;Zoc%gED^r<>3Y~zzizlLpJ{}P|eFfAcG#fy!K~<M<>D{kh+&#=sJpoLBjt*I%drTft{#2Alev_b+Ca50U!Z&>;Z%haggE^7z-{e3L>O1ggIgMXZ~cGiYCm5p_&aA5Jl|B!U8b4mz>DLVEqahz7>U8iE1_<ED}&vbHXAZy;@|Q`@^aw_9!t1Hb0YrfrSAzwzv^ta{(=Ek}<57f?1RUGLj)hT!RxKsR8p`rl%UZ9uSeE%YY9k#N_DBv+7_{*ZpG>7wjy3v3j98i?XZl1&JAX@Axe}pH#D0n@Fg;WEk&a=Q6R@iDU??(J;BG<el@?w5M1EVWA+Jw~*4O6g+)8IPs%}D4c~7qAx)PW!~j`$%Go3;xHC!Xkw-WW*G63fe|fKUb4YMQou`dF*B+&nZfb(@GC1^*Z}6JOzBc4H2(@B{99m;nkK*zpL$l70o5Q-bmf4Yy4f$=C)4y2lOS_#`C;|~iSMdgQy<j+7WhzeLg7r#6O#n@zRc!KW|4f4j*xgUR7Z*;(pw9{S~D1t>97qwJ&Ph7`e8p@3K0#M*@z7zs1@J_$s8{PqCNJgfdS580_ahRr6}Wu3qL?AuORNnbPXpwS_+xay@jb-1Frhwft{?Vs^K0$H5=@1Nen~8VJy@L1P6edcx=f<*X^hQ@RA*zb`BtUDFCY@UnapbL`MuCTAl@GAzf#g*N@Dk>``3=wmN!$(1L60k)j=LQD!#>dZ7m{f;03N?rr(D2ode#@X$sHI)oe(hA`M`3nkIR2%MUAfW&T(?^#l@T;7~UQ{3LUEfVtLyB^t^ZD)Ctf2vT4^K@(LOk0chT!|s3teMOg;-~Y!7yiL?EaYlXup*nr9eW{zLN8DL<J_%&@+O=L9n~)iJXG_94wyaRL=78I1m>`SQ}GGEb5X4MsPP+&;iUk0uuW3&1foOssHqw3evtf4MRSvS3zNKcHAm(4+t(*uEtd^mBmFBaAT*&?q}11cZH#@fVPO~R3=7n>0}dBpX@QnVz;SELiXMu{(P598-N2=u0!AVP7ci|h51t7|yV;=@k*OfJgG}7YBb#|Dc&}DIi#IQ~>;~RF$qd!0g|od20?(JXIo@VM^)iUa^qeRz4i{#JyO@Cq-F~o(&*x3Nk?*z94mAN`R*?a4xd3G0bXfd>tD?dH6I*Zjn;K6TGUKjA&l6_WKWVeFC_`RVM_y=V7^8fWT$8t~-ICBJ{GtjQl|9&YI#vi~i#%ibCTYbY#k?_Ln-quHEBAQOMH=_r7K?Gkt&m@r-mQ7Z#exCVLzqQ_6wEOMs>Ftxa-}<|zO}Z>lZ_q<<f`qAb*Wyb%dcN!SZwTP86f4E`hmBu#83XJ$OV>n!6xp{lx7GrCcKeJ_vH||rKH7yS_wf41z;_N8sA_!XN-IXE*_+jh1p@MGZ_TX0~K6WBzFHhxqOo(B0Yh!!OJwP{uFSjeJ8ih=wx*+Z+c~0_*<7O4J-Sm0B4_K{TI%Ma<14(%DDvX7kjG2>QJcunc+aGPOclXRMp<XXN=#2*dtC^&*zuS)D5>Wx~u&^9o30Ye=;zl`V*;!L~pTzqv9v920(El2Wp;1YEgVZYf*p_8Kg9D_@Zzon+dJ#1M9@7sl?$fLrEJ7u)xo}$%LMw!DZ|B2|Q@63vg69Fre3)*jsksQUR1>zzvU^2ET<R7*O4Wqv8W+z&|TLUh++9K&uYG&b2;=RDlG;T#?zLik^f5An~Jsmf*}V{45R&d(2=Lg`0-r&~%tVZ$O^&6cF&g!|VnC<u8>h')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_power(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
