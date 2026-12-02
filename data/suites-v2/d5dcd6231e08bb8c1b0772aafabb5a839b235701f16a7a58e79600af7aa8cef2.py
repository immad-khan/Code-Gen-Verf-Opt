
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_length as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oF%W~XAP?mPJyAJU#hP4w{?FZx^c!W5mq5_Aca8U(@OE^#!IDm>6%9p_B@Jr4Y>@VyIx5V_QN8O_tjkJ<|8B04o{hFShp6-#~{}x5jljQxu?VrmjH1M>I;3<Zu;x)ln0NKv)bpg!-cm<H{Lui)Jd<bace4@H?fXok}0q{(bOcco+Y2-j7PvI4YZ(-2(189yEjwkVUqWW_nnipM5)sN_7L_bAN3Va_!^Vnpv;O`ikkE&P-fK)MAz-uOR&_+H-9TXz0;3>snl*Mh)d#q>`YB%(=1^U}{$=`_^d8*S0g({l08hMHQ6*!3a6q1UsHL0g;O=oa|Pb;c+-Eo3XDcaf`f142_EVNcWX^<m)THw>Nlw;a{G!?a3Yo+0x;2dm_dnA3!(8>mxkwwRmoDh;4M+uCGN<pVe(9+BnO0vSFO0G@~HHqNJT8f~QH5Wz1inUVxGl5pYRble^BOC_nvRoPk<7Xw~sRte^g2RL+bva7eP{mqZm-9yYf(RSm(I`jJL?xD3J=0#JVT8UNo47$D=D7e+F+x4(4i>9{9W9m}%gg3r+2T6i+uD-k7{D+^d_flLx@j^SWQqI{a>{IwCBZW{1TFSZ(JLDU(mdl8Q?|m5z<g%bdG@rN)B_`p*J2`8Jz!bafe^uB+<I|F<p|eS&mrcc4YV6wS@E?MP~5j-B}c=SWx%;EabsBUM%9Zwcf3u=9kr#~emfBraTlyuu!B~XEk?Ax?M&fTtWTt|ZK8;8ug9XphfI3YIb*qRZ{FG&X~qwcd;b%u9y_K}%t*X4ef2YCJbcNgF`dbhf*8M;#;!Gubjr*$#>KJ|6i2jlf)c*A4o`AH?6RLx0Y&5IfbU<JXWulrRF0@C1Ni>wN-u27;>2I+Vh1w2_|5BGeDTvR&91(B_Uh{9;Q227{`|$C*T39EyUEL|7q527moMM$(r<o$`_~_tKx?M(<)1+FDKwu!^Eot6q4@%uXV9EO^E`4{EZij8efTL=zn6J<VRo<)FMK}0Zrd3hGk8FfI*Mulx7ovSG!;5Hz}BQwi9R=>4#4gQ%Z)E??=pcdL`Zq^wq=5&W|ACmFdMPLoMo92r&mi!x4q4&G;d{fq(z6M<OGMW5art1p%Ju8V|JON^e$EjCp<TuCWv4`=|)0Fy)IneRuMB8l3-ZkNqF!;xbv)4LbSB!V=hPB2VajzMlm22WeZ9ChLut{i)a+z-+9s#Gh3FeuEc5Mn0{*_!MP>8DAIZ6WPk+8!dsXTrG`4vff!X!kyBT<-ZFzB(y;ah)nX=fc`E@2*U^as2=WID%HM=A$r_<yYudLvIOMsnLCLJy-Ss>QG+>O8Zw|8m5B~G>*WZ2n^{;P!wq3u1fGPh0nja(6!5MjT{{xqn*+A8FN}4tTS=0QFSu0!Df!d`ohDutEJ)0#uQHMJ^`sPbS=bqciBY}|LCaysZSLbkw8R}};P-%I)Pr?IbC6qr?O=E)I!Rb)~jz^b$tlB%VB=w%Op=#=7T}sqiRBwB`|6AJJffBHqc5ofj-Syqz1e54@Im^BW`;3u;={POP0f$dTuzwy&VYHW<AddL<cU#f5j<E5b5BJhQGj1yC!a9@m*pT;f#mk?AYCP0Vh~^6r#%tFXAoi9KHR$dw8JZ}GvWqOMKU7^KywmV{c#quk#~5o#kxnJh=FyIh_wL-b7Q-d~4J7ykXb+scc!^Q&Q|7g2IUWdD%qq&t`r80yos~B}FJOjRxGRjPSWUSm1fo`lRjsxa1UmwI?*K)HL^ZH?7=Nn?$?6Vrh-P@F3lk#AekvB)ceVUTE=6|i9?R+bxDz*w)Rl3Yx@(r`SUrUw!$dZMb7h)IBUjc_>I~@#-)m>tg}Pc?x%F^Cs|$rX08CdFYLy0rxyIkF3mE-QBDbRa@D7^4q4_5=^RwI}rZ!8e94t<e4Bg60wKZcQ=4*v?%t)rx`a-S`bazXj^Xmg%Sy|4)kJN8LsaZSbk)*Qp7RS{LIdAol5lgIT+DF)XyDocLsfAzH>E$-YI4>)7a};bT0>907@yYf$J-WWY&`l+r8{1!X-0Ql;e*KGAs&8qPqsg`Srxury>0k6=PUlXI41ob+yt*dCjbYf~ml7B%eHr?hfY-2~Zwhn`5znUVZCCmmxjaL=n129;xl;pFp<3DcJNcrjn^;OjDt6qz_{x47y!SyC=hF7?1iSoqCVFvB>y5d784$95nf~VWJ3&?J*_v59?176u&T+XO5ozRzIf`5(C=!F%&x0W!7;p%NuW)!3zPOv@V&N+_t<F~X(t-6-X`KD+$N@x0+}<A`{advcE0yd&Rt_p0')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_length(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
