
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tup_string as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qK$#UE_5EW-MGvth9Ew+@{iR_z~imU8HD)(5{B#|RWDcNxeH<U|TDOx;IToV5%Uyy&H|AeOyXe`}WNRH<+BEfC|-FV%v8~SoGH#hgJ`y~;7vLZPslAB4VdMT1gk$fzYlOnm21Cv4ZlV=Av2a}H{R|i*Pt<^7*%ObfglItQlE|QBPInVo-x7WuP=SF5Q$;1@%;%8CLek5Otgcr$KKDeA*98LI{mj8FIm@~S`WJRcnA2ZgmV|j;jycZ@%%K`hm`SZ^4TPq0C3yiBT9P3T)YYD1ZR<ncRB39(cvL;ROkS`H!ymHxL4O?Dhkv$WwvdcMh_Pk{E7+Ezd`)6-%UT?oEdw(6A9)6&+l*94Kd%iz@b^7;lneD#X`eXZI=VZSe@bT8~@3$^NsM>e_Bg`V_uuEBOqpLKlkBl|@&i6pj_u#uV;stHHaa~BUE5ynaHm{vE;#?27l4NuFkel5&a^OsmN;#KrE>xnH-p9K(n`YSDE^ETd9To;luU1$3$*S2Mm#I3qkSay^x|WOp-SN59SwJr5Zg7ip%@cyzz0=EczKKwie)@Iy&#h0JXJvo)_VebuUo1v@*RTKCJ}Y~_ec0PSk}COA&}Uq0fsWFU@>1F&blyLHz44%vD?CmK#pe8>50>~9fkH=eT_U&#GLdZ1fuqp}C;+aX5fr?2I*<gMrPk<D0$6yh6oSC+u{Q9Rnb>R4Z!tg{JFxfGDZW)M!Y5~N6G{K8+9QFzWY(s#FA>CB*tRZg1L>fJood1gPWD(v)ob8fgdfVjL~nFinXK0;K@dZ<z-Ts&pw|rN_Xv#DV<cV5P#N(+V(D4byKd=Gyv%zu%2^k~K5IOQa%d^ZUHOrJAXb<%Zw=>ISFP4L%7NFs1MbWuMzAO|c`^pjhem@L*&u1wk}jtH3NYyC%&?hhIBP<Nto*EPR%Rg^f&|)UlsO?W&x<kt)T$)oWErD3YG>iz>7Ed3HuYuLRHa{MagU^TuH!()!ZIOTFR_D>U9WJ8`9sdR>iPty@b*;!to=>6G{B@F6;#C9ErA2eKDTw1oppnQxDtjJD7k1Xg$r!EPZO|fq;~RR7Q#M`x*i2x8f8rLL7gC|fA0~et&JRWG%RtnMmUCnq?HS>aWh%f*C1V6uz6KmudctTy0K8%iHg+_r9+WxX&e=f=78`P29($k1H>}-Lql?e06auA(+wU)c7Nwnjd}~0N^NJ)AH*ka?jtJJ852i4Ws~P{TJSpY87X)zYs{QZU%*7uXH&(#wzUP=4!Id{j<{unfZ@?zKMgd16oM$5EMf2AyfP*2$|5q*4E<0`yIhruPCqpKO2DfOSA+Vt^kSUmw(lDul8H6+>efRrU8ehV93YB#>eJ9&1*>2#N~g)wiYCL!+6_0%uV4YRSiY5`YC36~*n+%;;v5apLT8ryAkhwU+t~}i!8BGle>446k*#Q%RP&>AU_2c1jI?=0;avNOoROnl8G;hNKi3ADi!wvN`wM%ght&Pc!u^LK|IZxL^a%2w+6On*YesKH5q^73dZ++~O~37}Fa;@_`RkZDnrkB`>n7a?Ch0oIi}G()U;d`zZIcw##%B^_`4cZwX%%ph`q-j`rTIxVGUVPRbjz%63NZPZs$Ueq@EM!`wKs5pQbakAn^5VnO*YM45x8I_-nI<e)#Eg52OL7hmNhS;Wjcv%eba)^z^r>mJSekGONaZq3g;k71-YMV8gBB1g|#>M&x2{1v-+F+wB_wvxon#l9LA4>_i?VQwK9=m^;S;sUxNM-lr>h9O-1C>U=dkYJ&tB6f>g0mR|y3nL%RNy?VuaBZ)sPpzs*W7uA`o`i(Y(r?p3;Qc^(W;_1}>IioNdXE~9XD$k#&CfU#VFd<bvj{{ipLMLh')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tup_string(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
