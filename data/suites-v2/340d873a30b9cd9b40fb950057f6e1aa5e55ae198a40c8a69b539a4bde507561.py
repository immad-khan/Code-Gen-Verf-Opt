
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import positive_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZJ8u&~5I!8oN$eyjGFF<DNQjySL_tL)egG9pLxJTYMJ&Y6NI?fb0jhvVgp?xCM3E?<b_Fpe2NH?$AX0eV%*4C5v$Kyoi<Pyx%ihk+&VKXF?DjfIl3X3@UC932o5{K~fev2N3Uq(7mi~mUmc4fIf4|}N4|HSjT7`iLc$&<*_FD61_WO8iF)y}@AC0M}ap-EpiQNWtFuOYiU0wYTN2fvTqx)B~-$09<Qo`WN&RJ$p=M;>>*JF5^9coGEKty+8du3reXW6)Elv10*Ks&*9z%)Xa{sLu6W9I}q(AYW5I@H+N&z{ajB#A8o)y9ZGn^!i&Mq_6iJ)tzVOpV8*n2Kt-2r~7Z)?F{UTKu^E^a-@rf*jJVh5aWvt$-X2=8*SmuFb-MCd_&M4BA&|gZ1ZCw+bCL%*k#*ZiNlR&uPwGY@b;iGzCb-gP3{Hvphx|A*Aaso3^j<slBn>TVL)CoIcPF_iPf2j>8f@sCz}6*dlP$Mx!ETxB1o<P8Qj{<h%(EYea*_geeb)ra7DR^__UBFcj>$HYTU1Ib1E%Xq#Fym6-vEPd4}(N^PW9iHAbe>lH==vIu35o)gWRi}OnlKiuA64iWf)B+5=S4T$Ah9JLJ?Hw_4F#)R=XEuO^&P6QrUU;ZZTBCatqBz<0Uft}*gvV7XL^WR6uk~0U3X?&A~ZkSk!T}gdkn9WOws@fY)HSZ<b&<-h6!-Qw!C$<O^OA_|+$<8V!y=&A3*ysVafrQCQ(P*+U*(hZcSq7r!m-;Nsyrm^^^yABSvfo<)<;BS<&o-|lXGbz7zItf0t4<N+34o<M<f2oD92@x&B!<AVNX(hrk4&{^{*cMd{-JgWWCzOwMq)1hBBbf+#Y18yY@@U5v6xKsiL+pxsM(}CbVK=?FI*=0TpX5@gO0{K)s8#N9w%S~Q}QIwQRBiK%?<(2Uk*!qjHbxtuu%KOrCq2r$Y`}19t|vQOt~GRv%NoYVli@Kb@%$}?j9?8bQx+cBzXL(t5<g3wD`hg<6MMEHHTELS!^6}=WrT`b1$rEgBZ3c&bOTh<CrtfmXs-rAJHtznNf1g98P>1TNYn}i?y|v%+C?WKT5!#TxCEspUTC#^TZ_-5tOp5!-BI`QgNfp5;6}r?HaaS3Cd;&moEqyHx?`&8BLcy5K6Jlh@>ILcFB4MFLLEmm~d(1yO<KnOtI{x*?UepQ+je-E+77sl~}g$>oZChsRTV_mIH+h^A0VS$o6$6jlNqva_qM)$9Yd86z8_rbn<JdiR!Y%5qz;%S&EW^chU`0qqRlmc$so8NAt5T$490wS};aG@#G6F`(iSrl2OT<JTZsu4MTa$4s3qCVllY?j;ijA3|ft}OP<K^-yER%p2)!UsAE#0>h6o;pntt%xE%')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_positive_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
