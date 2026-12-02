
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import word_len as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*OKuZE5KV#zf-QmAkq~UdhQNZKl#dsfWQC9{kt|1Gc?ONgk<*DSZx9j^5=TIA0azg<4!{mh0Lf*Tv9YT^RsETsv7Jq#jC-o9Usb(&)y`S8u&}Ux;cPMeHCWyaUUfQ$_4@e1#a6c&u*T%?%SWtx{E{7ao0Dg!ivfIoE$$?(bWN1BdJzlTQD0a)xSf8EE>WL=6Wi7=p{uy<*KI6GF0aZjq;EvRitBNL*@OdB0>TC?*^xaX-XI-zgA4s!iPlZo5*gQ390D#gDs3YMHQ3J5^MrJLN8Qaj_L5t-P!vKe&~N-Q)z@e4{0;0)`{FZ|<Re{Xq|X@%79S!dXY7xgB^S7JCr+sJGNfhA3G)~M9c*1{u!Gv*Nf(~H23y{_Z9oLTc;*I%DZ4qaUW^v{rm2QXLl3}uHi(67Cc(87aEVmOECyPZs&Y&E#4##yB-@eAM1}%I@yu1Vyj$an6D@H7>{|tw>StDbikF;A0>OzkMxIbn)5Y<=K4~d20S3P4p`y(DR*z*DC%}K~Oxy_jzjsR#M{>5$DaeC88{`!u`u?=5fy${-aonK-(UZC3?vOi3l0itNVUQ{j*1`7+<MN1PO8&G2Q~q?I`IyY2DfL+VB{=YkqG$we{pP3+oqAzW$x2L4)pp-F2W{DIWMbBLE{sur9<PBjOiJYZ#LAGO46dX<b0^76CJrlmCRQSB1Gt=p&_gYSEw?GB8Z$!2afP8sJ*KP?CY@GBLg=(?GwH0v+RFJfOFFeD%J0Fsqe5;BIw&O@Me*^W072ta+}LO<hwVAZ%URa+P<l}#fzOt|gb<$-U9B>`5X84mX)8~&qy%&rbHSIVXe<!7u*yaCF(Nh@L8Qwg!h;8YCvzKyk6%w~+Q93m{J2;Mq0q>oU@2?n2~dKcG&NG#%yZ4uy6#b%kR6oEpwHfoEiSRMDOY4V8Y0@R?JeU2eRar1foS=U^C}Vq(T!`bMBtTBkA*=-ICTHISk?ZQl=B+`$LrIFNMDhLo(Nh$HuVfn4CR3YnUr`#)4D>!X1Bw1xGf;2|B(}b!b1mJ|DLVv=@h7Y;82O<jh|<~hmH3pWu7fN$_Yvk@O--|OkCD>6xKbR1Ife6(LDUbJbq3#uwZ+ri~I%&A<nrae^<Hmkp>iePlS13rzsE@KQ{d-hq|WKS8XVg{7x_|Qs)a>ZW?){&wEUA$BBGfgIy4(FckcaEvS_nL$%^AyvyxG=*pb4y5|HBvHI#Q$($w(k_bd6P4mVEmO5=suZ1N4QN)4C6q>><;?>D(U=)z)`PN?O`|lEKqq<Af!b=bF59<~KW&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_word_len(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
