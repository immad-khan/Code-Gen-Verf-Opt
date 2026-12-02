
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sort_numeric_strings as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DVOK%%Rcx}gN+9XXw)0RF+oT3IOb@8rWsX!bM>Z#`nsiLPIus~E=svcHIh#$d;D<>p4z;8g}4{%8(#B~oK@fJd@neQ9#(=*<Ads|^CU-n_|&V29J%%k@`&wHiys6qbSIZnV)V-Pj{AZiYVM~(4OqZhUO9svP>F1fMN9rk+o)yc+_>2&hPbUKa6nHR4BI0j$?Ko`J00N)dEGkM7lz9cwm^p6^cVUwJNExdFi+=7!$JQ*D|$ou_p8!nwru7@W9;BWB8slr`+bPO*EcM=fem(LVH4DSoi0$5Ez+y;QB&!+(AvIa-z;Rxm&UdYeoWcq$QdM=qvc8%b&PyUAFZ;bb&=D3rMn_TwkQ+A5rYzoe$;8+S^5b-(yn0E|#i?_>2j@Aj`l25dDWA=&G4ria}*qDBz)e(N8)$R~JQM)@JA42MWzfVXX1cV8EpA5D~hrX3gbUU4QGeyH@GCLf`<naOFk}rNC;9J5kbb4os6gXEvIbxg6@dSYT0Dgo=UA=a~oBaCKLvM0;`&N50{prv42QUop-no~Lm&ihq-R;wHZql<M9qVRtkJ6w!rlX&o1$c%}nfwFX{V#yW1cV1Llqb_<8rfXV6u7BGv~*xz0@5olnBX8vg;aV#esKywF!BciJtBXHQ8OUtgqqEOTnosxfL!bM=qO4Yn33o#V_F%piWCd?0bBxrf&)*EacaA8gu~v0BbZ5y5(<xx;dwEV9DW<`T4m-{!p!iWqG#xYo%a(QgfGHV9)8mhX6G$7J5wOS&p>C&(_0BoBPUbv5`*s5JRSO8SrIBqTy~U+TzDlN-T{v{#YAqm4gyAJx67D`VNnaOrfl|VB5L6^0AP*7>i}K@&`U@d2A-%oa)v0DI^xQia~#3@o!QoCZ8Qq-0bI2-dm@f2r=8R+E=Aa70H~)j6?OIC_ts)PrDMzBz=kQ45-t0@b4g9UjA7@JnmpM@%$^4CnAJY`Y&sr!UF}>MEi`Y=P`2%fnKu@f)dpL9E<=CCye~jK9WxGr1!QsD&XP|@jn6{24t`HPPqay9{kv1_QA#?;o5_Ijd2$}Igqy76jLO*njBfaLV3#o?w^q`YMW~Y1==jVr3kC{eyXVzaY$tF0cIUbUv!G!S;M;twV9+2uGrk9=0~K8l0koO552=PNY2Iq3n`9&4OJ!XvV+4xI6}h$LlMqYC5}fwL(j?qmNpW=X=lLPRy&8s&**9^7wu4BQk))C=!o&3gNv_UXV!RZ!Zuo{>S<^bpu)3Oj){@Ut`omO3Btpn54&*#puA9hGUAu{3RN8Dx0h=b9s1f1~@l3W0LtRbB_+wAck+zm9P)zGCR-Vq|-Zn8O&qU~}s3yL<U9Bd{u0*Rl=+DQxxpE6?i62rw!bGK|NXn=+^aoEH=i6oaNwb+l7tUJU<1$b*1VBA1SM@@<;LlRv2hZ0E{uIrLtZLj}ge>R5AAMKQqr-9$1PVx+%P86a4)qiGE~Ds;1X-D>5f7l@#}xszm{qxKRtjeMM@=E1`tvf6kflB;x00Y-NrzCwibv1z=IJ1=FfeAX5L06PB6h-Co;lmRxUUD1AZ4DVavl50Yz&)cR~Cm=1*k_aN>PkDbwL)r=Ld8|R*)u&ISKSxEqJc@J^bC0;yyFc!rv`XZew5yPE6%tXy$sZe!^lmdubVYX}y_eHy~miIyI^FgVD&Tc5^Wpqc|e$*1>^DZDgTqSM=}1T4+~-z_%L=XC1UU!SI)BlGKohO;-G|-+LDG<$|g5$=9oDiLf*`E|>?)l3_}Du#1aG%J&J<>X1eg-9;YBSc7)n*|hZ5Ir%;?=UsD}b}FX`o8+?6+L-J;IXk6RX^r24BUZT;m7<BY1t{PcQY}h%W7*tDy1N)C${EvWBS%<Y(5ea=R77Fpy`N9LYq1|($LUGmQ*H-0?fq06U0$!VD{WM6cCOC~f~6_zg!gK$u+bSQ)W%B=+;TGjEa#2uw=FUFm+PW2hP0BaE3lYH9%YK$H7|;S?ZZO$4=oJ#51X-p^M+6;j&V|7$=YH0xp{+?7EOh#+x9cF$o$qHsji>Yl1j#>3AqY+x}nhpLb=-66~??u#1ya!qNYKKtQ{e=37dwhsuinGuvDz-@MOVlol2}kRYKoVjViufF1IelX%@_D>WrsKC29@^6cuR%AekwF6MQf;TcVaSiD7o=rO$f?nFd_g4wm=_#kzorWxhE@D(ZpCw|^=1fbCc!FFr2)GR=qrv2zp`CA)wR@nDYj3zwj3_f}W;Rdbi1n(3=ncM>{kh_Slhi0*6C@hU54^<R1v$u>P`v@qkVnSIPURWl=f%teP@cRjeG3SJLVo*YT73wMyx##GYXH}Bp*Z)^t`t=t-<cZX)GSMf)1^t3jN1VIfNMubAWs99bFrn>c0d7bj&B_2f|B_4Z1{a}@(0}kxj+gW9qDbe^tPr6E-ig}Zq$S#qyx64yjj(G=;xaAn0l&6iLD%}F5Mo{%e0mXJ``%Vy=seP~3ju68e;$?Pl(iwL<^@~bbyBhgL#Ym-7#NAT!6OnZ5pH$-CLVCh@FV=jSo7{!HKLm7YsTJ$(CuWxw3%XB^@~Vgxc4igxzc71#deuc{RjxN;mJ4!T!8YB$2k9MF8Jop4cBH4(dz!^ZH(#WqiRTxSx!AKtrOw3Nf<k!ri7fh%-+dx;>l7Mu_4+@_ozb{Lz*|Lb)@cG=Z>V&FQX+7}!^+4oYakMc3>iUT_(`5D7mBiFIrB4@^|`>4C|0uFMw16C*Heq#c+g^Rd-Kk+sOoXPP^Q!mYl4-!ePLEgbOjv-D+bl!E9t%=7GIgGdob~(vG=CD{j$3EW))Ie<IexxRpsb3R}wUWzXIyo{t$f%b1T%AguF@r^>UD3#e4>}{2*!*|Jz?2<J)6Dfkq}?a7K~$S4*}P%*B2#Stl4jGpD_@rH1?E7O|D(H^q>~+ia<nmRpi*QOsd>#93_?_uAz+cpI&WXZy+8V>lCBmtqk1>lrOMkfxcajts8cht!jmrv26oCDwx`hLK21hG|tNol+NR$#7SD6xeZKNt+FXpXQOJwCy#vhRwBx>+O17s?|O4YTl~^FL-27F6^}`{RdfKo|g')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sort_numeric_strings(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
